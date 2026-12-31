<!-- Banner uses the Verge website artwork. Buttons and table labels are from the Verge Core README. -->
<h1><img src="assets/readme-hero.webp" alt="Verge Currency · XVG" width="100%"></h1>

**Verge Currency (XVG)** is an open-source blockchain and wallet ecosystem. Verge Core brings together native post-quantum payments, hybrid proof of stake, and encrypted messaging.

<p>
  <a href="https://github.com/vergecurrency/verge/releases/latest"><img src="assets/readme-download.png" alt="Download Verge Core" width="124" height="40"></a>
  <a href="https://vergecurrency.com"><img src="assets/readme-website.png" alt="Official website" width="112" height="40"></a>
  <a href="https://mempool.vergecurrency.com"><img src="assets/readme-explorer.png" alt="Mainnet block explorer" width="157" height="40"></a>
</p>

[![Verge Core master branch][badge-branch]](https://github.com/vergecurrency/verge/tree/master)
[![Verge Core master CI status][badge-ci]](https://github.com/vergecurrency/verge/actions/workflows/check-commit.yml?query=branch%3Amaster)
[![Verge Core MIT license][badge-license]](https://github.com/vergecurrency/verge/blob/master/LICENSE)
[![Verge Core release downloads][badge-downloads]](https://github.com/vergecurrency/verge/releases)

[Network and protocol](#network-and-protocol) · [Projects](#projects) · [Testnet](#testnet) · [Development libraries](#development-libraries) · [Project activity](#project-activity) · [Community](#community-and-contributions)

---

## Network and protocol

On mainnet, Verge Core schedules native post-quantum payments and stake bonding at block **9,759,120**, followed by the transition from proof of work to proof of stake at block **9,780,000**. Follow the [latest release notes](https://github.com/vergecurrency/verge/releases/latest) for upgrade guidance and the [mainnet explorer](https://mempool.vergecurrency.com) for the current block height.

| <img src="assets/readme-tables/layer.png" alt="Layer" width="64" height="26"> | Verge Core support |
| :-- | :-- |
| [**Post-quantum payments**](https://github.com/vergecurrency/verge#post-quantum-payments) | Receive XVG at native PQ addresses, move legacy balances to PQ, and use native PQ multisig. |
| [**StealthPQ**](https://github.com/vergecurrency/verge/blob/master/doc/pq-stealth-addresses.md) | Share a reusable receiving code that lets each sender pay to a fresh PQ address. |
| [**Hybrid proof of stake**](https://github.com/vergecurrency/verge#hybrid-proof-of-stake) | Bond XVG to participate in block production and checkpoint voting. Explore the [public testnet](#testnet) or read the [consensus specification](https://github.com/vergecurrency/verge/blob/master/doc/PQPoS-Consensus.md). |
| [**Encrypted messaging**](https://github.com/vergecurrency/verge#pq-secure-messaging) | Exchange encrypted messages with authenticated contacts using PQ chatkeys. |

See the [post-quantum test coverage](https://github.com/vergecurrency/verge#post-quantum-test-coverage) and [workflow runs](https://github.com/vergecurrency/verge/actions/workflows/pq-tests.yml) for automated checks across payments, wallets, staking, networking, and messaging.

## Projects

### Wallets

| <img src="assets/readme-tables/program.png" alt="Program" width="81" height="26"> | What it does |
| :-- | :-- |
| [**Verge Core**](https://github.com/vergecurrency/verge) | Reference full node and desktop wallet for payments, staking, and encrypted messaging. Includes the `verged` daemon and `verge-cli`. [Releases](https://github.com/vergecurrency/verge/releases) · [RPC reference](https://github.com/vergecurrency/verge/blob/master/RPC.md) |
| [**Verge XVR**](https://github.com/vergecurrency/vergexvr) | Wallet for Android and Meta Horizon OS. Supports legacy, PQ, and StealthPQ payments where enabled, with mainnet and testnet profiles. [Releases](https://github.com/vergecurrency/vergexvr/releases) |
| [**Verge iOS**](https://github.com/vergecurrency/vIOS) | Native wallet for iPhone and iPad. [App Store](https://apps.apple.com/us/app/verge-wallet/id6755309881) |
| [**VergeSlim**](https://github.com/vergecurrency/VergeSlim) | Lightweight desktop wallet for Windows, macOS, and Linux with integrated Tor. [Releases](https://github.com/vergecurrency/VergeSlim/releases) |

### Infrastructure and websites

| <img src="assets/readme-tables/resource.png" alt="Resource" width="90" height="26"> | What it does |
| :-- | :-- |
| [**Verge Mempool**](https://github.com/vergecurrency/verge-mempool) | Block explorer and Rust Electrum server. [Live explorer](https://mempool.vergecurrency.com) |
| [**ElectrumX**](https://github.com/vergecurrency/electrumx) | Indexes Verge transaction history for lightweight wallets, including support for PQ wallets. |
| [**Docker Verge Daemon**](https://github.com/vergecurrency/Docker-Verge-Daemon) | Container tooling for self-hosting a headless node. See also the [Docker tooling in Verge Core](https://github.com/vergecurrency/verge/tree/master/contrib/docker). |
| [**Verge website**](https://github.com/vergecurrency/vergecurrency.com) | Source for the [official site](https://vergecurrency.com), wallet downloads, protocol documentation, and developer guides. |
| [**XVG Tokens**](https://github.com/vergecurrency/XVGTokens.com) | Source for the [multichain XVG Tokens site](https://xvgtokens.com). |

## Testnet

Try wallet payments and integrations on Verge’s public testnet. Test XVG is free and has no monetary value.

| <img src="assets/readme-tables/resource.png" alt="Resource" width="90" height="26"> | How to use it |
| :-- | :-- |
| [**Mempool explorer**](https://testnet.vergecurrency.com) | Browse testnet blocks and check transaction confirmations. |
| **ElectrumX** | Set your Electrum client to Verge testnet and connect to `testnet.electrum-verge.cloud` on TLS port `51002`. [More connection options](https://vergecurrency.com/developers/#electrumx) |
| [**Testnet faucet**](https://faucet.vergecurrency.com) | Enter a public testnet receiving address to request free test XVG. |

### Verge XVR on Android

In [Verge XVR](https://github.com/vergecurrency/vergexvr), open **Settings** and turn on **Use testnet**. The app restarts with a separate testnet wallet. Open **Receive** to copy an address for the faucet.

### Verge Core

Download [Verge Core](https://github.com/vergecurrency/verge/releases/latest) and launch the desktop wallet with `verge-qt -testnet`. For a headless node, run `verged -testnet` in one terminal and check the network and sync status in another, or add the `--daemon` flag to have it run as a daemon process in the background.

```sh
verge-cli -testnet getblockchaininfo
```

Check that `chain` is `test`. When `initialblockdownload` is `false`, the node has finished its initial sync.

## Development libraries

| <img src="assets/readme-tables/library.png" alt="Library" width="81" height="26"> | Use |
| :-- | :-- |
| [`bitcore-lib-xvg`](https://github.com/vergecurrency/bitcore-lib-xvg) · [npm](https://www.npmjs.com/package/bitcore-lib-xvg) | Derive keys, work with Verge addresses, and build transactions offline in JavaScript. Supports legacy addresses, native PQ addresses, and StealthPQ. |
| [`@vergecurrency/nodejs-verge`](https://github.com/vergecurrency/nodejs-verge) · [npm](https://www.npmjs.com/package/@vergecurrency/nodejs-verge) | Verge Core RPC client for JavaScript and TypeScript. |
| [`verge-python3`](https://github.com/vergecurrency/verge-python3) | Verge Core RPC client for Python. |
| [`php-verge`](https://github.com/vergecurrency/php-verge) | Verge Core RPC client for PHP. |
| [`verge-ruby-client`](https://github.com/vergecurrency/verge-ruby-client) | Verge Core RPC client for Ruby. |

Install `bitcore-lib-xvg` with `npm install bitcore-lib-xvg` on Node.js 22.12 or later. The [developer portal](https://vergecurrency.com/developers/) has testnet node setup, [an offline address example](https://vergecurrency.com/developers/#bitcore-lib-xvg), and RPC examples for each language.

## Project activity

<p><img src="assets/core-stats.svg" alt="Verge Core stars, forks, watchers, and total release downloads" width="100%"></p>

[Stars](https://github.com/vergecurrency/verge/stargazers) · [Forks](https://github.com/vergecurrency/verge/forks) · [Contributors](https://github.com/vergecurrency/verge/graphs/contributors) · [Wallet releases](https://github.com/vergecurrency/verge/releases) · [CI builds](https://github.com/vergecurrency/verge/actions)

## Community and contributions

Read the [Core contribution guide](https://github.com/vergecurrency/verge/blob/master/CONTRIBUTING.md), browse [all Verge repositories](https://github.com/orgs/vergecurrency/repositories), or find ways to [get involved](https://vergecurrency.com/community/get-involved/).

<p>
  <a href="https://x.com/vergecurrency"><img src="assets/link-x.svg" alt="Follow Verge on X" width="88" height="36"></a>
  <a href="https://discord.gg/vergecurrency"><img src="assets/link-discord.svg" alt="Join Verge on Discord" width="100" height="36"></a>
  <a href="https://t.me/officialxvg"><img src="assets/link-telegram.svg" alt="Join Verge on Telegram" width="108" height="36"></a>
</p>

---

Open source since 2014 · [Verge Currency](https://vergecurrency.com) · [Explore the ecosystem](https://github.com/orgs/vergecurrency/repositories)

[badge-branch]: https://img.shields.io/badge/branch-master-363E48?style=flat-square&labelColor=171A1F
[badge-ci]: https://github.com/vergecurrency/verge/actions/workflows/check-commit.yml/badge.svg?branch=master
[badge-license]: https://img.shields.io/badge/license-MIT-236569?style=flat-square&labelColor=171A1F
[badge-downloads]: https://img.shields.io/github/downloads/vergecurrency/verge/total?style=flat-square&labelColor=171A1F&color=854568&label=downloads
