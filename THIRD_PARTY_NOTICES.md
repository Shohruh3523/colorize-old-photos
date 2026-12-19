# Third-party code

The `ddc/` folder contains the DDColor network architecture, copied from the
official DDColor repository: https://github.com/piddnad/DDColor
(Apache License 2.0, © the DDColor authors). Parts of it derive from
ConvNeXt (Meta Platforms, MIT License) and Mask2Former / DETR (Facebook, Apache 2.0 / MIT),
as noted in the file headers.

The model weights `ddcolor_modelscope.pth` are **not** included; they are published by the
DDColor authors (ModelScope) and mirrored at
https://github.com/HolyWu/vs-ddcolor/releases/download/model/ddcolor_modelscope.pth

Paper: Kang et al., "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders", ICCV 2023.

Only `colorize.py` and the documentation are original work under the MIT License.
