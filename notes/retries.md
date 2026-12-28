[← Profile](https://github.com/zlzcdm)　/　01　·　Python + SQLite

# One tool call, two deliveries

A support agent calls `open_ticket`. The database commits. The network drops the response. From the agent’s point of view, the call timed out. From the customer’s point of view, a ticket already exists.

```text
caller                     service                   database
  ├── r7, Missing parcel ────► ├── insert ────────────► ticket 1
  │        × response lost ────┤
  ├── r7, Missing parcel ────► ├── conflict → read ───► ticket 1
  ◄──────────── ticket 1 ──────┘
```

### Give the operation an identity

Generate a key before the first call and reuse it on every retry. Scope the key to the authenticated caller. Two customers can report the same problem, and one customer can report it twice on purpose.

In [the example](../examples/retries.py), the ticket itself stores the key. A unique constraint lets the database decide which insert wins. Within the same transaction, read the stored row and compare its subject with the incoming one.

| Caller | Key | Subject | Result |
| --- | --- | --- | --- |
| Alice | r7 | Missing parcel | Create ticket 1 |
| Alice | r7 | Missing parcel | Return ticket 1 |
| Alice | r7 | Wrong address | Reject conflicting reuse |
| Bob | r7 | Missing parcel | Create ticket 2 |

### Run it locally

From the repository root, run `python3 examples/retries.py`. The database lives in memory.

```text
first = 1, retry = 1
conflict: same key, different subject
tickets across both callers = 2
```

### What if two workers race?

A lookup followed by an unconditional insert leaves a gap. Two workers can both see an empty result before either writes. The unique constraint closes that gap, and the conflict handler lets the second worker read the winning row.

Run `python3 examples/test_retries.py -v` to try [the concurrent case](../examples/test_retries.py). Eight threads open separate connections to the same temporary SQLite file and wait at a barrier. Once released, they all submit the same request. The test checks both the number of stored rows and every returned ID.

SQLite serializes writes. This experiment checks the result under contention on one database. It says nothing about throughput or coordination across independent databases.

### Where the guarantee ends

This works while the ticket and its original subject remain intact. If subjects can change, keep an immutable copy of the original request. If tickets can be deleted, retain the key through the retry window.

A local transaction cannot roll back a remote email or payment. For an external effect, persist an outbox entry with the ticket and pass a stable key to a downstream service that supports deduplication. If that service cannot deduplicate, a timeout can still leave the outcome unknown.
