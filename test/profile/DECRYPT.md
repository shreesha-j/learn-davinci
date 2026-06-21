# Encrypted profile

`me.md.age` is this sample instance's profile, encrypted with [age](https://github.com/FiloSottile/age)
to an SSH ed25519 key (it holds personal/PII data, so the plaintext is not committed).

Decrypt (key owner only):

```sh
age -d -i ~/.ssh/id_ed25519 me.md.age > me.md
```

The plaintext `me.md` is git-ignored — it stays local and is never pushed.
