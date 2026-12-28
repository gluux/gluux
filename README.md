![GGbond — Backend / AI Systems](https://raw.githubusercontent.com/zlzcdm/zlzcdm/5d5ae0dbe6e6ec7ab313c1de52ebf508b742152a/header.svg)

I build backend services for AI applications. I’m especially interested in what happens when a model calls a tool twice, a worker crashes, or a response arrives too late.

**Working with**　Python · FastAPI · SQL · Docker  
**Exploring**　Retrieval · Tool use · Embodied AI

### Engineering notes

[**01　One tool call, two deliveries**](https://github.com/zlzcdm/zlzcdm/blob/main/notes/retries.md)　·　[Python example ↗](https://github.com/zlzcdm/zlzcdm/blob/main/examples/retries.py)

A support agent opens a ticket, but the response gets lost. Can the caller retry safely? A small SQLite experiment shows where to put the transaction boundary and when to reject a retry.
