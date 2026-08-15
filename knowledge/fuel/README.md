# Fuel domain

First-class providers:
1. Petrol
2. Shell
3. Turpak
4. Internal/derived fuel datasets

The public agent interface will converge on canonical operations such as:
- transactions/refuels
- cards/limits
- stations
- vehicle consumption
- reconciliation between sources
- anomaly detection

Provider adapters must preserve original transaction IDs, source timestamps, currency/units and raw provenance. Petrol must be included in all fuel-domain designs and comparisons.

No Petrol API contract is invented in this bootstrap. Add methods only after real provider documentation or captured approved API examples are supplied.
