# Nightscape + 3D aircraft composite

The approved cloud clip is produced by WeebLabs/Nightscape (MIT) in GitHub
Actions with a pinned commit and SwiftShader software WebGL. The 10-minute
master is five seamless 120-second segments rendered at exactly one world
tile period each (`speed = 32/15`, `t0 = 1 + index*256`), concatenated to
600.066 s and muxed with the looping rain/wind audio.

The aircraft is `A380_nologo.glb` from amvlab, CC BY 4.0, pinned in
`sources/plane/`. It is rendered as a transparent RGBA PNG sequence by
`plane/render.mjs` using Three.js `GLTFLoader` and headless Chrome, then
composited over the cloud master with ffmpeg's `gbrp` overlay. This avoids
the YUV chroma corruption recorded in the project README.

Timing: the flyby occupies t=270–330 s of the 10-minute clip (the middle),
with 3 s alpha fades at each end. The plane is absent at t=0 and t=600, so
the verified loop boundary is unchanged.

Verification gates in `.github/workflows/composite-plane.yml`:

- alpha present in the rendered plane, with transparent corners;
- `scene_cuts=0` for both HD and 4K outputs;
- sparse first/last-frame loop-boundary check;
- ffprobe resolution, frame rate, duration and audio duration.

The HD demo is the approval artifact. The 4K output is encoded in the same
run at 3840×2160 with a stateless lanczos upscale of the cloud background;
no temporal upscaler is used, because neighbouring-frame coupling would
break the seamless loop.

**Final owner decision:** the aircraft composite was reviewed and rejected.
The delivered final is the no-plane Nightscape loop, upscaled to 4K by
`.github/workflows/upscale-4k.yml`. The plane renderer remains in the repo for
reference only and is not used in the final deliverable.
