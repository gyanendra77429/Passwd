# my-wordlists

Apni personal wordlists ka collection, pentesting/CTF practice ke liye.

## Files

| File | Kya hai |
|------|---------|
| `dirs.txt` | Common directories/files (dir brute-force ke liye) |
| `subdomains.txt` | Common subdomain names |
| `usernames.txt` | Common default usernames |
| `passwords-top.txt` | Sabse common passwords |
| `mutate.py` | File se base words leke variations banane ki script |
| `genpass.py` | Terminal mein interactively poochh ke custom password list banane ki script |

## Usage

```bash
git clone https://github.com/<username>/my-wordlists.git
cd my-wordlists

# Directory brute-force
gobuster dir -u http://target -w dirs.txt

# Subdomains
gobuster dns -d example.com -w subdomains.txt

# Mutation (file se naam/company ki custom list)
python3 mutate.py base.txt --years 2020-2026 -o custom.txt

# Interactive password generator (terminal mein naam/pet/city poochega)
python3 genpass.py -o my-target.txt

# Duplicate hatana
sort -u custom.txt -o custom.txt
```

## Apni lists add karna

Nayi `.txt` file banao, ek line = ek entry, phir commit karo.

## Disclaimer

Sirf apne systems, labs, CTF ya jahan likhit permission ho wahi use karo.
