# 3D aircraft source

The aircraft used in the composited demo is:

- Model: `A380_nologo.glb`
- Repo: https://github.com/amvlab/aircraft-models
- Pinned commit: `main` at time of integration
- Licence: CC BY 4.0 (full text in `AMVLAB_LICENSE.txt`)
- Attribution: "Aircraft model by amvlab, used from https://github.com/amvlab/aircraft-models under CC BY 4.0. No airline livery or logos."

The alternate CC0 Boeing 747 model is retained as `b744.glb` from
https://github.com/zuujis-cc0/free-game-assets-aircraft (CC0 text in
`LICENSE.txt`) for licence comparison, but the A380 was chosen for its
detail and logo-free variant.

Model transformations: rendered with Three.js `GLTFLoader`, normalized to
the camera frame, with cool moonlit key/rim lighting to match Nightscape.
