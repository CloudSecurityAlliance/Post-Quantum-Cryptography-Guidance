# Application post-quantum cryptography readiness

Software people run, such as SSH, browsers, web servers and VPNs: one record per release, function and stack depth. Dates are drawn together in [timelines.md](timelines.md).

Working research, not independently tested or approved CSA guidance. Unknown is not a negative finding. Field definitions: [README](README.md).

<!-- BEGIN GENERATED: check_readiness.py -->
*Generated from [readiness.json](readiness.json) by `check_readiness.py`: 3 records, as of 2026-12-31. Edit the JSON, not this table.*

| Product | Release / patch | Since | Function | Stack depth | Where | Mechanism | Layer | Documented state | Sources, conditions and limits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OpenSSH | 9.0 | 2022-04-08 (release) | Key establishment | protocol | SSH via ssh, sshd | sntrup761x25519-sha512@openssh.com · hybrid | unknown | default; not tested | [OpenSSH 9.0 release notes](<https://www.openssh.com/txt/release-9.0>) (ssh(1), sshd(8): the hybrid Streamlined NTRU Prime + x25519 key exchange method is used by default) · Preferred by default. The peer must support it. · Not a NIST-standardized algorithm. Key exchange only; host and user keys are separate. |
| OpenSSH | 9.9 | 2024-09-19 (release) | Key establishment | protocol | SSH via ssh, sshd | mlkem768x25519-sha256 · hybrid | unknown | default; not tested | [OpenSSH 9.9 release notes](<https://www.openssh.com/txt/release-9.9>) ('This algorithm "mlkem768x25519-sha256" is available by default') · Offered by default, but not the first choice until 10.0. The peer must support it. · Key exchange only; host and user keys are separate. Upgrading OpenSSL does not add it to an older OpenSSH. |
| OpenSSH | 10.0 | 2025-04-09 (release) | Key establishment | protocol | SSH via ssh, sshd | mlkem768x25519-sha256 · hybrid | unknown | default; not tested | [OpenSSH 10.0 release notes](<https://www.openssh.com/txt/release-10.0>) ('the hybrid post-quantum algorithm mlkem768x25519-sha256 is now used by default for key agreement'); [OpenSSH: Post-Quantum Cryptography](<https://www.openssh.com/pq.html>) ('it was made the new default scheme in OpenSSH 10.0 (April 2025)') · Preferred by default. The peer must support it. · Key exchange only; host and user keys are separate. A distribution can change the default. |
<!-- END GENERATED -->
