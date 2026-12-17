# Objects and ownership on Sui

Everything on Sui is an object with a unique ID, a version and an owner.

- **Address-owned**: only that address can use it; transactions touching only these can skip consensus.
- **Shared**: anyone can use it; ordering needs consensus, so it costs more latency.
- **Immutable**: frozen forever, readable by all.

My takeaway: choose the ownership kind first, because it decides the performance profile of the app.
Open question for me: when is a shared object really needed versus passing an owned object around?
