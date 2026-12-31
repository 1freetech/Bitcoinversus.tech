# HPC and GPU computing curriculum expansion

Effective December 29, 2026. OSSlurm and OSCuda are appended after the original 43 subjects in the shared TechCert and OpenCert rotation. Existing forward/reverse positions and eligibility rules remain unchanged. Both tracks use three-digit sequential numbers beginning at .001; publication advances that track's next lesson. OSCuda is a curriculum naming convention, not a claim that NVIDIA CUDA is open source.

## OSSlurm

Title format: `OSSlurm.{number}: {topic}`.

Published: [OSSlurm.001: Introduction to Slurm Job Scheduling](https://bitcoinversus.tech/2026/12/29/osslurm-001-introduction-slurm-job-scheduling/) · [Gutenberg archive](../archive/2026/12/29/63821-osslurm-001-introduction-slurm-job-scheduling.gutenberg.html) · [QA](../editorial/published/2026-12-29-osslurm-001-63821.json).

Published: [OSSlurm.002: Partitions, Node States and sinfo](https://bitcoinversus.tech/2026/12/30/osslurm-002-partitions-node-states-sinfo/) · [Gutenberg archive](../archive/2026/12/30/64450-osslurm-002-partitions-node-states-sinfo.gutenberg.html) · [QA](../editorial/published/2026-12-30-reverse-osslurm-002-64450.json).

Next: **OSSlurm.003: Resource Requests, Memory and Wall Time**.

1. Introduction to Slurm job scheduling
2. Partitions, node states and sinfo
3. Resource requests, memory and wall time
4. Batch scripts and output files
5. Job states and pending reasons
6. Interactive allocations and srun
7. Accounting with sacct
8. Dependencies
9. Job arrays
10. Troubleshooting and responsible resource use
11. GPU allocation and CUDA jobs
12. Cluster workflow capstone

## OSCuda

Title format: `OSCuda.{number}: {topic}`.

Published: [OSCuda.001: GPU Execution Model — Threads, Blocks and Grids](https://bitcoinversus.tech/2026/12/29/oscuda-001-gpu-execution-model-threads-blocks-grids/) · [Gutenberg archive](../archive/2026/12/29/63820-oscuda-001-gpu-execution-model-threads-blocks-grids.gutenberg.html) · [QA](../editorial/published/2026-12-29-oscuda-001-63820.json).

Next: **OSCuda.002: CUDA C++ Toolchain and First Device Kernel**.

1. GPU execution model: threads, blocks and grids
2. CUDA C++ toolchain and first device kernel
3. Vector addition, memory allocation and transfers
4. Thread indexing and boundary checks
5. Grid-stride loops and launch configurations
6. Global, shared and register memory
7. Coalescing and memory access patterns
8. Warps and divergence
9. Synchronization and shared-memory reductions
10. Streams and asynchronous GPU work
11. Profiling and error handling
12. Reproducible GPU computing capstone

Authoritative course progress: [TechCert](https://github.com/1freetech/techcert/blob/main/lesson-rotation.json) and [OpenCert](https://github.com/1freetech/opencert.tech/blob/main/lesson-rotation.json). Verify published source, lesson code and current track progress before each release. The roadmap is not a record of completion beyond the listed published lessons.
