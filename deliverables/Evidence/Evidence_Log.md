# Evidence Log — Platform Verification Screenshots

Purpose: evidence for Table 4 (comparison of existing verification offerings) and Section 1.5 (gap in existing solutions) in `AS_1_Proposal`.

Rule: every screenshot must support one named claim in the proposal. No real contracts, no personal data, no account identifiers in the image.

Figure numbers below match the captions in `AS_1_Proposal.pdf` (Figure 1–9); Figures 10 and 11 are the architecture diagram and the schedule, which are not platform evidence and are not kept here.

| Fig. | Folder | Platform | Claim supported | Entry point | Captured | Account type | File |
|---|---|---|---|---|---|---|---|
| 1 | `01_Acrobat` | Adobe Acrobat | Baseline: a valid digital signature is reported as valid | Acrobat Reader, macOS | 2026-12-01 | Free Reader + self-signed digital ID | `fig01_acrobat_signature_valid.png` |
| 2 | `01_Acrobat` | Adobe Acrobat | "Signed verification report: Limited" — a signed PDF reports an invalid signature once one clause is altered | Acrobat Reader, macOS | 2026-12-01 | Free Reader + self-signed digital ID | `fig02_acrobat_signature_invalid.png` |
| 3 | `02_Fadada` | 法大大 Fadada | Verification is platform-bound: the documented workflow starts from contracts already completed on Fadada | fadada.com product page | 2026-12-01 | Public page | `fig03_fadada_workflow_own_platform.png` |
| 4 | `02_Fadada` | 法大大 Fadada | A PDF not signed on this platform cannot be verified — the page returns 該文檔無簽名或簽名未驗證/無法識別 | fadada.com/product/check | 2026-12-01 | Personal | `fig04_fadada_not_platform_signed.png` |
| 5 | `03_Qiyuesuo` | 契约锁 Qiyuesuo | The signature parses and the file is unmodified, but the certificate cannot be confirmed — 簽名有效性未知, 0/1 | Qiyuesuo public verification | 2026-12-01 | Public page | `fig05_qiyuesuo_certificate_unknown.png` |
| 6 | `03_Qiyuesuo` | 契约锁 Qiyuesuo | "Private deployment: Expensive" — the on-premise edition is a customised deployment with no published price | qiyuesuo.com 私有化部署 page | 2026-12-01 | Public page | `fig06_qiyuesuo_private_deployment.png` |
| 7 | `04_WPS` | WPS Office | WPS opens the signed PDF and outlines the signature, but exposes no command that validates it | WPS Office for macOS, Protect tab | 2026-12-02 | Free desktop app | `fig07_wps_no_validation_command.png` |
| 8 | `05_esign` | e簽寶 eSign | The signature is not registered as present at all — 文件未发现签章，请检查后重新上传 | esign.cn/site/verify | 2026-12-02 | Free account | `fig08_esign_no_signature_banner.png` |
| 9 | `05_esign` | e簽寶 eSign | The same banner in place on eSign's public verification page after the signed file is uploaded | esign.cn/site/verify | 2026-12-02 | Free account | `fig09_esign_verify_page.png` |

Folder order follows the comparison order in Table 4: Acrobat → Fadada → Qiyuesuo → WPS → eSign.

## Capture notes

**Figures 1 and 2 (Acrobat).** Both screenshots were taken in Acrobat Reader on macOS with
the signature panel opened, at 51.3% zoom and with matched window sizes, so the two read
as a single before/after comparison.

- The signing identity is a self-signed digital ID created inside Acrobat
  (`Test Signer <test.signer@example.com>`, 2048-bit RSA, valid to 2031-12-01). No
  real personal identity appears in either image.
- Figure 1: the banner reads 已簽署，且所有簽名均有效 (green tick) and the panel lists
  "修訂版本 1：由 Test Signer 簽署".
- Figure 2: the same signature, but the penalty clause was changed from 5% to 25%
  after signing. The banner reads 至少有一個簽名無效 (red cross).
- The edit was applied by `01_Acrobat/work/tamper_demo.py` (PyMuPDF): the original
  `5%` glyphs are removed with a redaction, then `25%` is drawn at the same position
  and font size, so nothing is merely covered by a white box and text extraction also
  returns 25%.
- Caption wording: the banner is a light-blue bar carrying a red cross icon, so
  describe it as "Acrobat reports *At least one signature is invalid*" rather than as
  a red warning banner. Do not claim an in-Acrobat live edit — the modification was
  applied by an external tool and the file was re-saved, which is why Acrobat reports
  the signature as invalid rather than as "document modified after signing".
- Both screenshots also show the advisory 文件包含圖層，請仔細檢閱可見度 (the document
  contains layers). This is Acrobat flagging PDF optional-content groups and is
  unrelated to the tampering; if it is mentioned at all, present it as a general PDF
  visibility risk rather than as evidence of the edit.

**Figures 3 and 4 (Fadada).** Figure 3 is the vendor's own workflow page, not a test run:
it states that the starting point is a contract already completed on Fadada, which is
the claim the figure supports. Figure 4 is the result of uploading the Acrobat-signed
file to the public check page, which returns 該文檔無簽名或簽名未驗證/無法識別. No
Fadada-signed baseline file was captured (the earlier draft listed one as Figure 4a);
the Table 4 wording therefore rests on the workflow page plus the failed check, not on a
side-by-side of two signed files.

**Figures 5 and 6 (Qiyuesuo).** Figure 5 shows the verification result for the same
Acrobat-signed file: the signature block is recognised and the file is reported as
unmodified since signing, but the certificate is marked 簽名有效性未知 and the score
reads 0/1. Figure 6 is the on-premise product page, which presents the edition as a
customised deployment without a published price — the source of the "Expensive" cell in
Table 4. No Qiyuesuo-signed baseline (earlier 5a) was captured.

**Figure 7 (WPS).** WPS Office opens `contract_0_signed.pdf` and draws a red outline
around the signature field, but the Protect tab lists no verify command; the figure shows
the tab open with the signature on screen. The claim is limited to "no command to
validate", not "reports the signature as invalid".

**Figures 8 and 9 (eSign).** Figure 8 is the banner strip cut from Figure 9 so the exact
wording is readable at page size. Figure 9 is the full page after upload: the file is
accepted by the form, and the banner 文件未发现签章，请检查后重新上传 appears at the top
of esign.cn/site/verify. Together they support the statement that eSign does not register
the signature as present at all. Nothing in either image identifies the account.

## Work files (Acrobat)

`01_Acrobat/work/` keeps every stage so the demonstration can be reproduced:

- `contract_0.pdf` — original, unsigned (copied from `FinalProject/pdf-inspector-web/test_samples/original/`)
- `contract_1.pdf` — spare original if a second run is needed
- `contract_0_tamper_0.pdf` — pre-existing tampered sample, unsigned (for reference)
- `contract_0_signed.pdf` — the original signed in Acrobat with the self-signed ID
- `contract_0_signed_tampered.pdf` — source of Figure 2, penalty clause altered to 25%
- `tamper_demo.py` — script that regenerates `contract_0_signed_tampered.pdf`
- `test_signer.p12` — the self-signed digital ID (password kept separately; **never publish or commit this file**)

Never edit the copies inside `test_samples/`; all work happens here.
