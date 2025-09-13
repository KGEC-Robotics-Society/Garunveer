with import <nixpkgs> {};

(python3.buildEnv.override {
  extraLibs = with python3Packages; [
    numpy
    requests
    opencv4.override { enableGtk2 =true; }
  ];
}).env
