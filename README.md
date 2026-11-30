# CTF_tools — NanoCTF Miscellaneous Challenges

This repository now includes four independently solvable NanoCTF miscellaneous challenges.

| Challenge | Category | Difficulty | Points | Artifact |
|---|---|---:|---:|---|
| Dead Air | Misc / Steganography | Easy | 100 | WAV |
| Paper Trail | Misc / Forensics | Easy | 150 | PDF |
| Clockwork | Misc / Scripting | Medium | 300 | JSON |
| Packet Symphony | Misc / Network Forensics | Hard | 400 | PCAP |

## Build artifacts

Run **Build NanoCTF misc artifacts** from GitHub Actions. Configure the repository Actions secret `NANOCTF_FLAG` or variable `NANOCTF_FLAG` with the event flag before running. The workflow uploads all four files as `nanoctf-misc-artifacts`.

Local generation (Python standard library only):

```sh
FLAG='nanoCTF{your_flag_here}' python3 challenges/dead-air/generate.py
FLAG='nanoCTF{your_flag_here}' python3 challenges/paper-trail/generate.py
FLAG='nanoCTF{your_flag_here}' python3 challenges/clockwork/generate.py
FLAG='nanoCTF{your_flag_here}' python3 challenges/packet-symphony/generate.py
```

Generated files are written to `dist/`.

## Deployment

Distribute only the relevant artifact from the Actions download. Do not distribute generator or organizer validation scripts. Challenge descriptions and intended solve paths are in each challenge's `challenge.md`.

## Flag format

`nanoCTF{...}`

Each challenge has exactly one valid flag and no decoys.
