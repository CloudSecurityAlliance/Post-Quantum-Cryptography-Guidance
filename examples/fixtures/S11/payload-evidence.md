# Payload key protection evidence (fictional)

- **Vendor note** (OrderBus 5.2 release notes, published 2026-09-30): "For each message, the sender runs ML-KEM-768 (FIPS 203) encapsulation to the recipient's key; the shared secret derives the AES-256-GCM key that encrypts the payload."
- **Our test** (2026-12-08, staging broker cluster, OrderBus 5.2.1): captured 20 messages; each payload header carried an ML-KEM-768 ciphertext of 1,088 bytes; decryption failed when the ML-KEM private key was withheld.
- **Scope:** the staging cluster only. Production runs OrderBus 5.2.1, per the deployment manifest dated 2026-12-01; production payload configuration and recipient keys have not been checked.
