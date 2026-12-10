# ATB Coin (ATBC) Protocol Specification

Status: Initial draft — not implemented or audited.

## 1. Project Identity
- Name: ATB Coin
- Ticker: ATBC
- Type: Independent blockchain
- Design inspiration: Bitcoin

## 2. Monetary Policy
- Nominal maximum supply: 21,000,000 ATBC
- Initial block subsidy: 50 ATBC
- Halving interval: 210,000 blocks
- Decimal precision: 8 places
- Premine: None

## 3. Proposed Consensus Parameters
- Proof of Work
- Proposed hash algorithm: SHA-256d
- Target block interval: 600 seconds
- Difficulty adjustment: To be specified and tested

## 4. Important Notes
- Halving rewards must use integer smallest units.
- Integer rounding may result in a final supply slightly
  below 21 million ATBC.
- Network parameters, genesis block, difficulty rules,
  transaction rules and security require implementation.
- These parameters are proposals, not a working blockchain.

## 5. Development Roadmap
1. Finalize protocol parameters.
2. Select and pin a Bitcoin Core base version.
3. Implement ATBC chain parameters and genesis block.
4. Build a private test network.
5. Test mining, transactions and wallets.
6. Arrange independent security review.
