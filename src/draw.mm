#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <fstream>
#include <vector>
using namespace std;
int main(int argc, char **argv) {
    @autoreleasepool {
        if (argc < 3) {
            fprintf(stderr, "Expected width, sampling factor and optional overlay mode.\n");
            return 2;
        }
        int w = atoi(argv[1]), h = w * 9 / 16, ss = atoi(argv[2]);
        if (w < 16 || w > 4096 || w % 16 || ss < 1 || ss > 4)
            return 2;
        auto d = MTLCreateSystemDefaultDevice();
        if (!d)
            return 3;
        auto q = [d newCommandQueue];
        NSError *err = nil;
        auto lib = [d newLibraryWithSource:[NSString stringWithContentsOfFile:@"src/studio.metal"
                                                                     encoding:NSUTF8StringEncoding
                                                                        error:nil]
                                   options:nil
                                     error:&err];
        if (!lib) {
            NSLog(@"%@", err);
            return 1;
        }
        auto pipeline = [&](bool z) {
            auto a = [MTLRenderPipelineDescriptor new];
            a.vertexFunction = [lib newFunctionWithName:z ? @"shadow" : @"vs"];
            if (!z) {
                a.fragmentFunction = [lib newFunctionWithName:@"fs"];
                a.colorAttachments[0].pixelFormat = MTLPixelFormatRGBA16Float;
            }
            a.depthAttachmentPixelFormat = MTLPixelFormatDepth32Float;
            NSError *e = nil;
            auto p = [d newRenderPipelineStateWithDescriptor:a error:&e];
            if (!p) {
                NSLog(@"%@", e);
                exit(1);
            }
            return p;
        };
        auto flat = pipeline(true), pbr = pipeline(false);
        auto resolve = [d newComputePipelineStateWithFunction:[lib newFunctionWithName:@"finish"]
                                                        error:&err];
        auto texture = [&](int x, int y, MTLPixelFormat fmt) {
            auto a = [MTLTextureDescriptor texture2DDescriptorWithPixelFormat:fmt
                                                                        width:x
                                                                       height:y
                                                                    mipmapped:NO];
            a.usage = MTLTextureUsageRenderTarget | MTLTextureUsageShaderRead;
            a.storageMode = MTLStorageModePrivate;
            return [d newTextureWithDescriptor:a];
        };
        auto depth = texture(w * ss, h * ss, MTLPixelFormatDepth32Float),
             shadow = texture(3072, 3072, MTLPixelFormatDepth32Float),
             color = texture(w * ss, h * ss, MTLPixelFormatRGBA16Float);
        auto z = [MTLDepthStencilDescriptor new];
        z.depthCompareFunction = MTLCompareFunctionLess;
        z.depthWriteEnabled = YES;
        auto ds = [d newDepthStencilStateWithDescriptor:z];
        ifstream g("frames/geometry", ios::binary), tr("frames/transforms", ios::binary);
        int n = 0;
        if (!g.read((char *)&n, 4) || n < 1 || n > 1024 || !tr)
            return 4;
        vector<int> counts(n);
        g.read((char *)counts.data(), n * 4);
        if (!g)
            return 4;
        size_t bytes = 0;
        for (auto c : counts) {
            if (c < 0 || c % 3)
                return 4;
            bytes += size_t(c) * 64;
        }
        if (bytes == 0 || bytes > d.maxBufferLength)
            return 4;
        auto vertex = [d newBufferWithLength:bytes options:MTLResourceStorageModeShared];
        if (!vertex || !g.read((char *)vertex.contents, bytes))
            return 4;
        int mode = argc > 3 ? atoi(argv[3]) : 0;
        int layers = mode == 2 ? 2 : 1;
        auto overlay = [d newBufferWithLength:1920 * 1080 * 4 options:MTLResourceStorageModeShared];
        ifstream hud("frames/cards", ios::binary), marks("frames/leaders", ios::binary),
            specs("frames/cards-meta", ios::binary);
        int previous = -1;
        float meta[9] = {float(mode)};
        auto pixels = [d newBufferWithLength:w * h * 4 * layers
                                     options:MTLResourceStorageModeShared];
        vector<float> T((n + 1) * 16);
        ifstream mask("frames/visible", ios::binary);
        vector<unsigned char> visible(n);
        ifstream animation("frames/flex", ios::binary);
        vector<float> weights(n);
        auto matrices = [d newBufferWithLength:n * 64 options:MTLResourceStorageModeShared];
        int frame;
        while (scanf("%d", &frame) == 1) {
            @autoreleasepool {
                if (frame < 0 || frame >= 4800)
                    return 5;
                mask.seekg(frame * n);
                mask.read((char *)visible.data(), n);
                tr.seekg(frame * T.size() * 4);
                tr.read((char *)T.data(), T.size() * 4);
                memcpy(matrices.contents, T.data(), n * 64);
                animation.seekg(frame * n * 4);
                animation.read((char *)weights.data(), n * 4);
                float params[20];
                memcpy(params, T.data() + 16 * n, 64);
                params[16] = w;
                params[17] = h;
                params[18] = clamp((frame - 4368.f) / 4, 0.f, 1.f);
                params[19] = frame;
                if (mode) {
                    int shot = frame / 96;
                    if (shot != previous) {
                        previous = shot;
                        hud.seekg(shot * 1920 * 1080 * 4);
                        hud.read((char *)overlay.contents, 1920 * 1080 * 4);
                        specs.seekg(shot * 24);
                        specs.read((char *)(meta + 3), 24);
                    }
                    marks.seekg(frame * 8);
                    marks.read((char *)(meta + 1), 8);
                    if (!marks || !hud || !specs || !mask || !tr || !animation)
                        return 7;
                }
                if (!tr || !animation || !mask)
                    return 6;
                auto cmd = [q commandBuffer];
                for (int j = 0; j < 2; j++) {
                    auto pass = [MTLRenderPassDescriptor renderPassDescriptor];
                    pass.depthAttachment.texture = j ? depth : shadow;
                    pass.depthAttachment.loadAction = MTLLoadActionClear;
                    pass.depthAttachment.clearDepth = 1;
                    pass.depthAttachment.storeAction = MTLStoreActionStore;
                    if (j) {
                        auto c = pass.colorAttachments[0];
                        c.texture = color;
                        c.loadAction = MTLLoadActionClear;
                        c.clearColor = MTLClearColorMake(.014, .024, .04, 1000);
                        c.storeAction = MTLStoreActionStore;
                    }
                    auto enc = [cmd renderCommandEncoderWithDescriptor:pass];
                    [enc setRenderPipelineState:j ? pbr : flat];
                    [enc setDepthStencilState:ds];
                    [enc setVertexBuffer:vertex offset:0 atIndex:0];
                    [enc setVertexBuffer:matrices offset:0 atIndex:1];
                    [enc setVertexBytes:weights.data() length:n * 4 atIndex:3];
                    if (j) {
                        [enc setVertexBytes:params length:80 atIndex:2];
                        [enc setFragmentBytes:params length:80 atIndex:2];
                        [enc setFragmentTexture:shadow atIndex:0];
                    }
                    int start = 0;
                    for (int i = 0; i < n; i++) {
                        if (visible[i] && T[i * 16 + 14] < 950)
                            [enc drawPrimitives:MTLPrimitiveTypeTriangle
                                    vertexStart:start
                                    vertexCount:counts[i]];
                        start += counts[i];
                    }
                    [enc endEncoding];
                }
                auto e = [cmd computeCommandEncoder];
                [e setComputePipelineState:resolve];
                [e setTexture:color atIndex:0];
                [e setBuffer:pixels offset:0 atIndex:0];
                [e setBytes:params length:80 atIndex:1];
                [e setBuffer:overlay offset:0 atIndex:2];
                [e setBytes:meta length:36 atIndex:3];
                [e dispatchThreads:MTLSizeMake(w, h, 1)
                    threadsPerThreadgroup:MTLSizeMake(16, 16, 1)];
                [e endEncoding];
                [cmd commit];
                [cmd waitUntilCompleted];
                if (cmd.error) {
                    NSLog(@"%@", cmd.error);
                    return 1;
                }
                fwrite(pixels.contents, 1, w * h * 4 * layers, stdout);
            }
        }
    }
}
