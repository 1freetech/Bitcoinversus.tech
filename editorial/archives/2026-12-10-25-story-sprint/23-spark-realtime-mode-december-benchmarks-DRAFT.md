---
title: "December Spark Benchmarks Show Why Checkpointing Matters for Streaming Latency"
date: 2026-12-10
category_id: 10
status: draft
seo_description: "Databricks reports lower tail latency for stateless Spark 4.3 pipelines, while stateful workloads still have synchronous checkpoint constraints."
---

Databricks published new benchmark results on December 9 comparing Apache Spark Real-Time Mode with Apache Flink and examining the effect of asynchronous progress tracking. The report concerns Spark 4.3, which was released in October, rather than a new December software release.

The results highlight an important engineering problem: the time taken to preserve recovery information can affect how quickly a streaming application delivers its output. That becomes particularly significant when a system must respond to incoming events within fractions of a second.

## Processing events as they arrive

Batch processing operates on a bounded collection of information. Streaming processing handles a continuing sequence of events, such as equipment telemetry or messages entering a network. A micro-batch groups incoming events into small batches before executing a computation.

Real-time execution attempts to handle events with less waiting between arrival and processing. Its usefulness depends on the application's latency requirement. A dashboard that updates once per minute does not necessarily need the same infrastructure as a system that reacts immediately to an equipment fault.

Stateful processing retains information across events. For instance, a service that calculates a running total for each device needs to remember earlier measurements. Stateless processing can evaluate each event without preserving that type of application state.

## Recovery can interrupt processing

A checkpoint records information that helps a system recover after a failure. Depending on the application, this can include the position reached in an input stream and information accumulated during computation.

Synchronous checkpoint operations require processing to wait for the relevant save operation. Asynchronous operations allow some work to continue while recovery information is being persisted. Implementing that separation requires careful coordination so that a failure does not leave the system with an inconsistent understanding of what has already been processed.

In a vendor-reported stateless Kafka pipeline test at 100,000 events per second, Databricks measured 849 milliseconds of 99th-percentile end-to-end latency without asynchronous progress tracking and 61.3 milliseconds with it. That is a reduction of approximately 92.8 percent.

The 99th percentile, or P99, describes a value at or below which approximately 99 percent of observations fall. It reveals slower events that can be obscured by an average or median.

## Comparing engines fairly

The same report gives a separate comparison of Spark and Flink pipeline latency, excluding Kafka input and output time. The reported P99 values were 27.7 and 27.4 milliseconds respectively. Those measurements should not be directly compared with the earlier end-to-end results because their measurement boundaries differ.

The authors also note that stateful Real-Time Mode queries still use synchronous progress tracking. Developers should therefore evaluate their own workloads, checkpoint intervals and state sizes before assuming comparable latency.

The December benchmark provides evidence for a particular improvement, not universal superiority for either engine. An appropriate evaluation should consider resource use, failure recovery, supported operations, sustained throughput and the actual latency distribution under representative conditions.

## Related technical reading

[SQL transaction and recovery principles](https://bitcoinversus.tech/2026/12/07/ossql-011-sql-transactions-savepoints-rollback-commit/) · [Python multiprocessing logging](https://bitcoinversus.tech/2026/10/12/ospython-038-multiprocessing-logging/) · [EtherCAT real-time frame processing](https://bitcoinversus.tech/2026/10/14/osetc-036-ethercat-basics-frame-processing-topology-distributed-clocks-working-counters-troubleshooting/) · [Bandwidth-delay product and throughput](https://bitcoinversus.tech/2026/11/29/bandwidth-delay-product-tcp-window-100gbps-rtt-network-throughput-explained/).

*Source: [Primary announcement or technical report](https://www.databricks.com/blog/spark-now-best-engine-batch-and-real-time-processing), 2026-12-09.*
