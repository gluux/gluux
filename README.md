![GGbond — Backend / AI Systems](https://raw.githubusercontent.com/zlzcdm/zlzcdm/5d5ae0dbe6e6ec7ab313c1de52ebf508b742152a/header.svg)

I build backend services for AI applications. I’m interested in how agents recover when a tool times out, a worker crashes, or a message arrives twice.

**Stack**　Python · FastAPI · SQL · Docker<br>
**Exploring**　Retrieval · Tool use · Embodied AI

### Engineering notes

**01　[One tool call, two deliveries](https://github.com/zlzcdm/zlzcdm/blob/main/notes/retries.md)**

A support agent opens a ticket and loses the response. What happens when it tries again?

In this SQLite experiment, **8 workers** submit the same request at once. All 8 get the same ticket ID, and the database stores **1 ticket**.

[Read the design](https://github.com/zlzcdm/zlzcdm/blob/main/notes/retries.md)　/　[Python example](https://github.com/zlzcdm/zlzcdm/blob/main/examples/retries.py)　/　[Concurrency test](https://github.com/zlzcdm/zlzcdm/blob/main/examples/test_retries.py)
