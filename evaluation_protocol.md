# Evaluation Protocol

This artifact ships synthetic fixtures only. For official evaluation:

1. Download the current benchmark data and rules from the benchmark maintainers.
2. Record benchmark version, data split, command line, environment, and output files.
3. Run the adapter or model on the official input format.
4. Run the official scorer or submit through the official process.
5. Report only accepted results, with configuration and artifact hashes.

Local checks in this bundle verify determinism, parsing, and packaging. They are not leaderboard evidence.
