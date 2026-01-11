{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  packages = with pkgs; [
    uv
    python312
  ];

  shellHook = ''
    # Set LD_LIBRARY_PATH to include nix-ld libraries for Python packages with native extensions
    export LD_LIBRARY_PATH="$NIX_LD_LIBRARY_PATH''${LD_LIBRARY_PATH:+:}$LD_LIBRARY_PATH"

    echo "Python development environment ready!"
    echo "Run 'uv run pytest' to test"
  '';
}
