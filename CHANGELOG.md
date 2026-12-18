# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

## Unreleased

### Fixed

- Include the second signature in the id of a deserialized transaction, so it matches the id from the builder
- Sign a transaction that is already signed without including its previous signature, so the new signature verifies

## 3.0.0 - 2026-12-11

### Fixed

- Deserialize the vendor field into `vendorFieldHex`, which also fixes the id of transactions with a vendor field
- Serialize transactions that only have a `vendorFieldHex`
- Write the vendor field length in bytes, so non-ASCII vendor fields serialize correctly
- `verify_schnorr_secondsig` returns `True` when valid, like the other verify methods
- Deserializing an unsigned transaction leaves `signature` unset instead of an empty string

### Removed

- HTLC lock, claim and refund transactions (builders, serializers, deserializers and constants), as HTLC only exists on devnet
- `HTLC_LOCK_EXPIRATION_TYPE`; `set_expiration` now only accepts an integer
- Broken `sign` methods on the `Vote` and `DelegateRegistration` builders (use `schnorr_sign`)
- Unused internal `_handle_transaction_type` and `_handle_signature` methods on `Transaction`

## 2.0.0 - 2021-09-21

## Fixed

- Add amount option to HTLC transactions

## 1.0.0 - 2020-02-11

### Added

- Implement AIP11
- Implement AIP18

## 0.1.1 - 2018-08-29

### Fixed

- created network objects instead of loading network settings from an ini file which is not included in the built package

## 0.1.0 - 2018-08-27

- Initial Release
