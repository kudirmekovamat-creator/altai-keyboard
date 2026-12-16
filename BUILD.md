# Build 1.0.4

Use Node.js 22 and Keyman compiler 18.0.255. From the repository root:

```sh
python3 validate.py
npm install -g @keymanapp/kmc@18.0.255
kmc build keyman/source/altai.kmn
mkdir -p keyman/build
mv keyman/source/altai.kmx keyman/source/altai.js keyman/build/
kmc build keyman/source/altai.kps
```

GitHub Actions uploads `altai-compiled` and `altai-installable`. Compilation of this merged snapshot remains to be verified. CLDR schema validation remains pending.
