# Build instructions (v0.8)
Install Node.js 22 and Python 3. Run from repository root:

```sh
python validate.py
npm install -g @keymanapp/kmc@18.0.255
kmc build keyman/source/altai.kmn
```
Expected outputs: altai.kmx and altai.js beside the source. Fix any compiler errors before packaging. In Keyman Developer create a package project, add both compiled files and welcome.htm, select language alt, save altai.kps in keyman/source and compile with `kmc build keyman/source/altai.kps`. The KPS must be verified before adding it to CI. No KMP is supplied yet.

GitHub: upload repository contents including .github; open Actions > Build Altai keyboard > Run workflow. On success download altai-compiled from Artifacts. This workflow has not yet been executed remotely.

CLDR drafts are not submission-ready. Do not treat XML parsing as schema validation.
