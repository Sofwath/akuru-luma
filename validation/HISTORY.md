# Historical validation records

The current v0.5 font reports are listed in `VALIDATION-Smart.md`. Each identifies the current font hash. `editor-build-verification.json` identifies the current HTML and both embedded font binaries.

Earlier copied reports were removed from the current validation directory to prevent old hashes and old outcomes being mistaken for current release evidence. Their exact original files remain under `work/font_connections/v05/historical-copies/` in the development workspace, and the v0.4 tree is unchanged. `baseline-metadata.json` records their hashes, original locations and summaries.

The archived `previous-smart-validation.json` is an earlier exhaustive compiler test with **641,118 passes and 102 failures**. Its failures are preserved as failures. The later compiler fix prevents suffix re-entry after temporary filled/held glyphs. Current `release-validation.json` reruns all affected context rules and conflict guards, representative remaining rules, typed-word samples and proof cases. It does not claim that the full exhaustive suite was repeated or that these counts measure linguistic accuracy.

The archived optical-spacing report describes the v0.3 gate, and the archived editor report describes the previously tested spelling engine. The current release preserves the editor engine/model bytes and the original optical-spacing behavior in the checked default contexts. Earlier source/provenance and reconstruction reports describe those earlier builds; they are not current browser or native-app validation.

The standalone `FiliManuscript-Handwriting-Sample.png` is explicitly retained as a historical v0.2 reference comparison. Current connection and spacing proofs are `connected-ink-variants.png` and `outer-spacing-proof.png`.
