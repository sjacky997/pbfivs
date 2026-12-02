# Evidence Log — Platform Verification Screenshots

Purpose: evidence for Table 4 (comparison of existing verification offerings) and Section 1.5 (gap in existing solutions) in `AS_1_Proposal`.

Rule: every screenshot must support one named claim in the proposal. No real contracts, no personal data, no account identifiers in the image.

| Fig. | Platform | Claim supported | URL / entry point | Date captured | Account type | File |
|---|---|---|---|---|---|---|
| 3a | Adobe Acrobat | Baseline: a valid digital signature is reported as valid | Local application (Acrobat Reader, macOS) | 2026-12-01 | Free Reader + self-signed digital ID | `01_Acrobat/fig3a_acrobat_signature_valid.png` |
| 3 | Adobe Acrobat | "Signed verification report: Limited" — a signed PDF reports an invalid signature once one clause is altered | Local application (Acrobat Reader, macOS) | 2026-12-01 | Free Reader + self-signed digital ID | `01_Acrobat/fig3_acrobat_signature_invalid.png` |
| 4a | 法大大 Fadada | Baseline: own-platform signature verifies successfully | fadada.com |  | Personal (mobile) | `02_Fadada/fig4a_fadada_signed_ok.png` |
| 4 | 法大大 Fadada | Platform-bound — a PDF not signed on this platform cannot be verified | fadada.com 验证 / 验签 entry |  | Personal (mobile) | `02_Fadada/fig4_fadada_not_platform_signed.png` |
| 5a | 契约锁 Qiyuesuo | Verification is offered as part of a closed signing suite | qiyuesuo.com product page |  | Public page | `03_Qiyuesuo/fig5a_qiyuesuo_verification_page.png` |
| 5 | 契约锁 Qiyuesuo | "Private deployment: Expensive" — deployment pricing is quote-only | qiyuesuo.com 私有化部署 page |  | Public page | `03_Qiyuesuo/fig5_qiyuesuo_private_deployment.png` |

Fill in the captured date and the exact page URL after each capture. If a personal account is used, crop or mask the phone number, company name and any certificate holder details.

## Capture notes

**Figures 3a and 3.** Both screenshots were taken in Acrobat Reader on macOS with the
signature panel opened, at 51.3% zoom and with matched window sizes, so the two read
as a single before/after comparison.

- The signing identity is a self-signed digital ID created inside Acrobat
  (`Test Signer <test.signer@example.com>`, 2048-bit RSA, valid to 2031-12-01). No
  real personal identity appears in either image.
- Figure 3a: the banner reads 已簽署，且所有簽名均有效 (green tick) and the panel lists
  "修訂版本 1：由 Test Signer 簽署".
- Figure 3: the same signature, but the penalty clause was changed from 5% to 25%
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

## Work files (Acrobat)

`01_Acrobat/work/` keeps every stage so the demonstration can be reproduced:

- `contract_0.pdf` — original, unsigned (copied from `FinalProject/pdf-inspector-web/test_samples/original/`)
- `contract_1.pdf` — spare original if a second run is needed
- `contract_0_tamper_0.pdf` — pre-existing tampered sample, unsigned (for reference)
- `contract_0_signed.pdf` — the original signed in Acrobat with the self-signed ID
- `contract_0_signed_tampered.pdf` — source of Figure 3, penalty clause altered to 25%
- `tamper_demo.py` — script that regenerates `contract_0_signed_tampered.pdf`
- `test_signer.p12` — the self-signed digital ID (password kept separately; **never publish or commit this file**)

Never edit the copies inside `test_samples/`; all work happens here.
