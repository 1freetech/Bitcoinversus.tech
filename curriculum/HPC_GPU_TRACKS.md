# HPC and GPU computing curriculum expansion

Effective December 29, 2026. The registered lesson sequence now includes OSSlurm and OSCuda, appended after the original 43 subjects in the shared TechCert and OpenCert rotation. Existing forward/reverse positions and eligibility rules remain unchanged. Both new tracks use three-digit sequential numbers beginning at .001; publication advances only that track's next lesson. The OSCuda identifier is the curriculum's naming convention, not a claim that NVIDIA CUDA is open source.

## OSSlurm: Open Source Slurm Workload Management

Title format: `OSSlurm.{number}: {topic}`.

1. Slurm fundamentals: clusters, partitions, nodes and jobs
2. Batch scripts and sbatch resource requests
3. Job monitoring with squeue, sacct and scancel
4. Interactive allocations and job steps with salloc and srun
5. CPU, memory, wall time and GPU requests
6. Job arrays and dependencies
7. Accounts, fair-share and partition policies
8. Environment modules and reproducible workloads
9. GPU allocation and CUDA jobs
10. Troubleshooting pending and failed jobs
11. Resource utilization, accounting and efficiency
12. Cluster workflow capstone

## OSCuda: CUDA GPU Computing

Title format: `OSCuda.{number}: {topic}`.

1. CUDA fundamentals: host, device, kernels, blocks and threads
2. CUDA tooling, nvcc and device discovery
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

Authoritative course progress: [TechCert](https://github.com/1freetech/techcert/blob/main/lesson-rotation.json) and [OpenCert](https://github.com/1freetech/opencert.tech/blob/main/lesson-rotation.json). Verify published source, lesson code, and current track progress before each release. The lesson stack is a roadmap, not a record of completed lessons.
