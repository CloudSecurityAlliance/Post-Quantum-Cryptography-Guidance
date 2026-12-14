# Payload key protection evidence (fictional)

- **Vendor note** (OrderBus 5.2 release notes, published 2026-09-30): "Message payload keys are encapsulated with ML-KEM-768 (FIPS 203) and payloads encrypted with AES-256-GCM."
- **Our test** (2026-12-08, staging broker cluster, OrderBus 5.2.1): captured 20 messages; each payload header carried an ML-KEM-768 ciphertext of 1,088 bytes; decryption failed when the ML-KEM private key was withheld.
- **Scope:** the staging cluster only. Production runs OrderBus 5.2.1, per the deployment manifest dated 2026-12-01.
