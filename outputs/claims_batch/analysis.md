# Legacy Modernization Analysis: claims_batch

## Public-Safety Note

This analysis is generated from synthetic legacy-style source files. It is designed for public portfolio demonstration and does not contain private product code, customer data, or internal architecture.

## Component Inventory

| Component | Type | Description |
| --- | --- | --- |
| `CLAIMB01.nsp` | Program | Synthetic Natural-like batch program for public demo use only. |
| `CLAIMVAL.nss` | Subprogram | Synthetic validation subprogram for public demo use only. |
| `CLAIMHDR.nsd` | Data definition | Synthetic DDM-style field definition for public demo use only. |

## Call Graph

```mermaid
graph TD
  CLAIMB01 --> CLAIMVAL
```

## Data Access

| program | operation | target |
| --- | --- | --- |
| CLAIMB01 | READ | CLAIMHDR-VIEW |
| CLAIMB01 | UPDATE | CLAIMHDR-VIEW |

## Business Rules

| program | condition | action |
| --- | --- | --- |
| CLAIMB01 | IF CLAIM-STATUS = 'P' | MOVE 'R' TO CLAIM-STATUS |
| CLAIMVAL | IF CLAIM-AMOUNT > 10000 | ESCAPE ROUTINE |

## Risk Register

| program | risk | detail |
| --- | --- | --- |
| CLAIMB01 | Hard-coded business value | IF CLAIM-STATUS = 'P' |
| CLAIMVAL | Hard-coded business value | IF CLAIM-AMOUNT > 10000 |

