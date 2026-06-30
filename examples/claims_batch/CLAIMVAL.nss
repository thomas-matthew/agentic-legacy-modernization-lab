* Synthetic validation subprogram for public demo use only.
DEFINE DATA PARAMETER
  01 CLAIM-ID     (A10)
  01 CLAIM-AMOUNT (N9.2)
END-DEFINE

IF CLAIM-AMOUNT > 10000
  ESCAPE ROUTINE
END-IF
END
