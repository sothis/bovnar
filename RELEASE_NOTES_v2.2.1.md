# Bovnar 2.2.1 — three denial-of-service fixes, and nine bug fixes

**A patch release of the 2.2 line: same format (spec 1.2), same C ABI, same
public headers.** No C symbol was added or changed, so `libbvnr.so.2` keeps
its soname and a program built against 2.2.0 runs against 2.2.1 unchanged.
Upgrade if a Bovnar reader takes input you do not control: three of the fixes
are published security advisories.

## Install

```bash
pip install --upgrade bovnar     # pure-ctypes bindings + bundled shared library
```

```toml
[dependencies]
bovnar = "2.2.1"                 # Rust; no C compiler needed on MSVC or macOS
```

Prebuilt archives for Linux, FreeBSD, macOS (universal, arm64 and x86_64) and
Windows (MinGW and MSVC), the single-file amalgamation and the source tarball
are attached to the GitHub release, with a `SHA256SUMS` file.

## Security

Each of the three is a work bound that the input, rather than the caller,
decided.

- [GHSA-4j76-9w83-hf89](https://github.com/sothis/bovnar/security/advisories/GHSA-4j76-9w83-hf89)
  (high) — **the range check for integers wider than 64 bits was quadratic.**
  It rebuilt the bound 2^w-1 as a decimal digit array for every value, so a
  197 KB document of `uint:32768` values cost 17.8 s of CPU. The literal is
  parsed once and its bit length compared against w, and the decimal parse
  takes several digits per multiply-add; the same document reads in 0.13 s.
  Which values are in range did not change.

- [GHSA-pfrf-mfhm-36pj](https://github.com/sothis/bovnar/security/advisories/GHSA-pfrf-mfhm-36pj)
  (medium) — **`max_conversion_length` allowed a fixed 9865-digit drift**
  between differing units, so a near-unity conversion (`m` to `km`) still
  expanded a 9800-digit value from a nine-byte literal before the render cap
  refused it. The allowance is measured from the actual conversion factor.

- [GHSA-r7c3-97mv-9vgw](https://github.com/sothis/bovnar/security/advisories/GHSA-r7c3-97mv-9vgw)
  (medium) — **a blocking socket's receive or send timeout was swallowed.**
  The fd backend retried `EAGAIN` through `poll()` with no timeout, and an
  expired `SO_RCVTIMEO` / `SO_SNDTIMEO` reports that same errno, so
  `bvnr_read()` never returned while the peer stayed silent. The backend asks
  the descriptor whether it is non-blocking instead of inferring it from the
  errno.

## Fixed

- **C writer:** an illegal `bvni` width or base is refused before the key goes
  out, so a failed call no longer leaves a dangling `.k=` in the output; a
  reduced number whose buffer cannot be allocated sets `ser_error`.
- **C lexer:** with `strict_version`, a bad byte in the leading comment no
  longer lets the `#!bovnar` directive escape the version check.
- **C DOM:** the 256 MiB octet cap reports `error_value_out_of_range`, not
  `error_scanner_callback_failed`.
- **C float:** `bvn_float_alloc` and `bvn_float_init_buf` zero the reserved
  tail.
- **Rust:** a memory writer with an absurd capacity returns `Error::Argument`
  instead of aborting, and a hand-built `Value::Fraction` with a huge
  power-of-two or power-of-five denominator is refused at
  `FRACTION_EXPONENT_CAP` instead of spinning `dumps`.
- **Python:** a wrong argument type is a `TypeError`: `Unit(5)`, and
  `DomDoc.parse` / `dom_parse` with something that is not `bytes`,
  `bytearray`, `memoryview` or `str`. The two parse functions now accept the
  same types.

The full list is in [CHANGELOG.md](CHANGELOG.md) under 2.2.1.

## How it was released

2.2.1 is the first release cut from cherry-picks on `2.2.x`. Every fix
landed on `main` first, and the branch carries it with `git cherry-pick -x`.
An earlier `v2.2.1` tag cut from `main` failed CI and published nothing: no
GitHub release, no PyPI or crates.io upload and no Zenodo record. It was
deleted, and the tag was cut again from the branch.
