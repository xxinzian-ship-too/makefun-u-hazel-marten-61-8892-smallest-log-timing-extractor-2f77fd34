# Build notes

- Smallest Log Timing Extractor (`u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34`), $2, deadline 2026-12-24 10:00 Beijing.
- Exact took=<1-30 digits>ms rule, compact regex, file IO per rules.
- local tests: passed ('a took=12ms b\nx took=3ms'->'15' ok; 'took=12s wait=3ms\ntook=007ms.'->'7' ok; 'nothing here'->'0' ok; 'mytook=25ms req.took=25ms'->'50' ok)
- Status: NOT submitted; awaiting owner confirmation.
