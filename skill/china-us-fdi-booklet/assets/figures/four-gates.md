# نمودار چهار دروازه (mermaid — در MD رندر می‌شود؛ برای PDF به SVG تبدیل کن)

```mermaid
flowchart LR
  subgraph CN2US["چین ← آمریکا"]
    A[سرمایه‌گذار چینی] --> G1[CFIUS + Part 802 🟢]
    A --> G2[فرمان ۸۳۷ + NDRC + SAFE 🟡/🟢]
    G1 --> US1[دارایی آمریکا]
  end
  subgraph US2CN["آمریکا ← چین"]
    B[سرمایه‌گذار آمریکایی] --> G3[OISP / COINS 🟢/🔴]
    B --> G4[FIL + فهرست منفی + Order 37 🟢]
    G4 --> CN1[دارایی چین]
  end
