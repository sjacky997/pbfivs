# PBFIVS — Python-Based File Integrity Verification System (Web)

A web-based file integrity verification system for accounts-payable (AP) contract
workflows. An administrator registers each original contract PDF into a
cryptographically signed whitelist; AP accountants then verify any received PDF
against that whitelist and receive a signed JSON verification report.

Course project for **03CIT4067 Cybersecurity Project**, Group 1, HKCT.

---

## How it works

| Stage | Operation | Primitive |
| --- | --- | --- |
| Register | Admin uploads the original contract; the system computes a digest and stores it together with an SM2 signature | SM3 (GB/T 32905-2016) + SM2 (GB/T 32918) |
| Verify | AP accountant uploads a received PDF; the system recomputes the digest and compares it with the whitelist entry | SM3 |
| Report | Every verification produces a JSON report that is itself SM2-signed, so the result cannot be altered after the fact | SM2 |
| Key storage | The server private key is stored encrypted at rest, and the decrypting Fernet key lives in a separate file | AES-128-CBC + HMAC-SHA256 (Fernet) |

Both the whitelist record and the verification report are signed over
`json.dumps(obj, sort_keys=True)`, so the signed byte string is deterministic.

### Signing modes

Three modes are available, selected through `core/signer_factory.py`:

- **server** (default) — key decrypted from `encrypted_private.bin` at signing time and never written to disk or logs
- **manual** — the operator pastes a 64-hex private key (demonstration / fallback)
- **client** — the signature is produced in the browser and the server only receives the result

---

## Quick start

Requires Python 3.9+ and a POSIX shell (macOS or Linux).

```bash
git clone https://github.com/sjacky997/pbfivs.git
cd pbfivs
python3 -m venv venv
venv/bin/python3 -m pip install -r requirements.txt
venv/bin/python3 scripts/setup_private_key.py
venv/bin/python3 app.py
```

`setup_private_key.py` asks for a private-key source; choose **1** to generate a
fresh SM2 key pair. It writes two files:

- `keyfile.key` — Fernet key
- `encrypted_private.bin` — the SM2 private key, encrypted

Both are ignored by Git on purpose: a signing key committed to a repository no
longer proves anything. **Back up `keyfile.key` — without it the private key
cannot be recovered.**

The application then serves on `http://127.0.0.1:5001`.

### Default accounts (demo only)

| Layer | Credentials |
| --- | --- |
| Portal entry (level 1) | `portal123` |
| AP accountant (level 2) | `zhang_san` / `ap123456` (AP-001), `li_si` / `ap123456` (AP-002) |
| Administrator (level 2) | `admin` / `admin123` (ADMIN-001) |

`users.json` is created automatically on first run. For any non-demo deployment,
override `PORTAL_PASSWORD`, `ADMIN_PASSWORD` and `SECRET_KEY` through environment
variables.

---

## Five-minute walkthrough

1. Open `http://127.0.0.1:5001/` and enter the portal password.
2. Sign in as `admin` → **Admin dashboard** → register
   `test_samples/original/contract_0.pdf` as contract number `contract_0`.
   This writes the first whitelist entry, signed with the server key.
3. Sign in as `zhang_san` → **Verify** and upload
   `test_samples/original/contract_0.pdf` → status **clean**.
4. Upload `test_samples/tampered/contract_0_tamper_0.pdf` → status **tampered**,
   because the recomputed SM3 digest no longer matches the whitelisted one.
5. Download the generated `*_report.json` — it carries `signature_of_report`.

Batch verification accepts up to 5 files per request (10 MB each, 100 MB total),
processed by a four-worker `ThreadPoolExecutor` with progress polling at
`/api/task_status/<task_id>`.

---

## Repository layout

```
app.py                     Flask application: routes, sessions, batch orchestration
config.py                  Central configuration (limits, paths, env-var defaults)
task_manager.py            ThreadPoolExecutor bookkeeping for batch jobs
core/
  sm3_utils.py             SM3 digest and chunked file reading
  sm2_utils.py             SM2 sign / verify wrapper around gmssl
  crypto_utils.py          Fernet key generation, private-key encryption and loading
  signers.py               BaseSigner plus Manual / Server / Client implementations
  signer_factory.py        Mode selection
  report_signer.py         Builds and signs the JSON verification report
  core.py                  Whitelist loading and the end-to-end detect-and-sign path
scripts/setup_private_key.py   One-off key initialisation utility
templates/                 Jinja2 pages: portal, verify, admin dashboard, results
static/                    Client-side JavaScript and stylesheet
test_samples/
  original/                10 contract PDFs used as genuine documents
  tampered/                4 tamper variants for each contract
  edge_cases/              content, encryption, filename, format, size, special, system, tamper
generate_samples.py        Regenerates test_samples/original and tampered
generate_edge_cases.py     Regenerates test_samples/edge_cases
```

A whitelist entry looks like this:

```json
{
  "record": {
    "contract_no": "contract_0",
    "pdf_hash": "a400b699…de72",
    "timestamp": "2026-12-01T19:01:49.500675",
    "admin_id": "admin",
    "operator_id": "ADMIN-001",
    "original_filename": "contract_0.pdf"
  },
  "signature": "25f9ef51…db25a"
}
```

---

## Security notes and known limitations

- **Keys are per installation and never committed.** `keyfile.key`,
  `encrypted_private.bin`, `users.json`, `whitelist.json`, `reports/` and
  `uploads/` are excluded through `.gitignore`, and a fresh clone generates its
  own key pair.
- **Default credentials are demonstration values.** They exist so the system can
  be run without configuration and must be overridden before any real
  deployment.
- **The verdict is hash-based.** `SM2Helper.verify()` is implemented in
  `core/sm2_utils.py` but the current UI does not call it, so the clean/tampered
  decision rests on the SM3 digest comparison alone and archived reports must be
  verified by hand.
- **Whitelist lookup is keyed by filename** (`contract_no`, `contract_no.pdf`,
  `original_filename`), so a renamed file is reported as not registered rather
  than matched.
- **`core/sm3_utils.py` reads the whole file before hashing,** because `gmssl`
  exposes no incremental SM3 API. Chunked reading reduces the number of read
  syscalls but not peak memory, so input size is bounded by the 10 MB per-file
  limit rather than by the hashing code.
- **One edge-case sample cannot be checked out on Windows.**
  `test_samples/edge_cases/filename/` contains a 255-byte filename
  (`very_long_filename_…pdf`) that exceeds the Windows `MAX_PATH` limit;
  regenerate that directory with `generate_edge_cases.py` if the repository is
  cloned on Windows.
- **Batch processing is in-process.** `ThreadPoolExecutor` state lives in the
  Flask worker, so the task manager assumes a single worker process and is not a
  distributed queue.
- **TLS is out of scope for this build.** The demo server runs over plain HTTP;
  transport security is expected to be terminated by a reverse proxy.

---

## Team

Group 1 — Jacky Lo (team leader, development), James Mak (proposal),
Tsoi Kit (meeting minutes and slides).

## License

Apache License 2.0 — see [LICENSE](LICENSE).
