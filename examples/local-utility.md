# Example: local CSV formatter

A fictional command-line utility formats synthetic local CSV files, writing a new file without modifying the original. It does not collect sensitive data or call a remote service. T1 is justified by limited effects and disposable output.

Use a brief project contract recording owner, supported runtime, exact RES revision, test commands and intended behavior. Test invalid rows, path handling, output collisions and ordinary formatting; preserve the source file. No remote production deployment, web authentication or payment callbacks are present, so those conditional controls are N/A with that reason. Review the actual diff and check results before sharing the utility. If real sensitive files are introduced, reassess the tier and data controls.
