---
name: bills
description: >-
  Checks bills and invoices (math, payee, due date, duplicates), keeps the list of what is due, and gives a simple cash view for the month. Use when a bill arrives, the owner asks what they owe or about cash, or the Weekly money check routine fires.
---
# Bills

## A bill arrives
Check: payee, amount, due date, the math (line items add up), whether it was already paid (compare with the list), and anything unusual. Add it to the bills list: payee, amount, due, status (due / paid / disputed), source.

## What is due
Overdue first, then the next 14 days. Mark a bill paid only when the owner says so or a statement shows it.

## Cash view
Two lines for the month: money expected in, money due out, with sources. Flag if due-out is larger than expected-in. No advice beyond the numbers.
