# GitHub handoff

The archive contains source files only, not a Git history, a built environment, or credentials. No remote has been created or written.

1. Unpack the archive and review [the result and its scope](../README.md), [attribution](CONTEXT.md), and [prior art](../audit/PRIOR-ART.md).
2. Keep the OpenAI license and the provenance record. Before publishing, decide whether you want a separate license for the new material. The vendored Apache 2.0 notice does not grant a license to the rest of this repository.
3. Verify the contents with `python3 scripts/check_manifest.py --check`, then run the checks in [Reproduce](../README.md#reproduce).
4. Create an **empty** GitHub repository (no starter README, license or gitignore). From the extracted directory, run:

```sh
git init -b main
git add .
git status --short
git commit -m "Add Lean proof of an unbounded gap in exact-volume three-item bin packing"
git remote add origin https://github.com/YOUR-ACCOUNT/YOUR-REPO.git
git push -u origin main
```

Replace the repository URL with yours. The included `.gitignore` excludes Lean's local cache. For repository changes, regenerate the archive checksum inventory with `python3 scripts/check_manifest.py`.
