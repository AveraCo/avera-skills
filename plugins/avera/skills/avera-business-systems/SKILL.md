---
name: avera-business-systems
description: "Reads and updates Avera's own systems through the internal Avera MCP connectors: prices, clients, quotes, invoices and payments (Avera Billing), domains and DNS (Avera Domains), client devices, alerts, patching and scripts (Avera RMM). Use for \"what do we charge for\", \"quote this client\", \"renew the domain\" or \"reboot the TELC iMac\"."
---

# Avera business systems

Avera runs one internal MCP server with a separate connector for each system. Which connectors a person has depends on their role, so check which ones are available before relying on any of them.

| Connector | Tools start with | Backend | Use it for |
|---|---|---|---|
| Avera Billing | `billing_` | Invoice Ninja | Prices, products, clients, quotes, invoices, recurring invoices, payments |
| Avera Domains | `domains_` | Synergy Wholesale | Domains, renewals, DNS records, nameservers, registration |
| Avera RMM | `rmm_` | NinjaOne | Client organisations, devices, alerts, patching, scripts, maintenance |

ServiceM8 has its own official connector and isn't part of this server.

## Pricing: Invoice Ninja is the source of truth

- Before quoting any price, call `billing_list_products` with a `search` term and use the price it returns.
- Never quote a price from the company brain, an old email or memory without checking it here first.
- If no product matches, say so and ask. Don't make up or estimate a price.
- Prices are in AUD, ex GST. Check the product's tax fields.

## Reading

- **What a client owes:** `billing_list_clients`, then `billing_list_invoices` with `client_id` and `state: "unpaid"` or `"overdue"`.
- **Past quotes:** `billing_list_quotes` with `client_id` and `include_line_items: true`.
- **Upcoming renewals:** `domains_list` with `expiring_within_days: 60`.
- **A client's machines:** `rmm_list_organizations`, then `rmm_list_devices` with `organization_id`.
- **What's wrong right now:** `rmm_list_alerts`.
- **Anything else:** `billing_api_get` or `rmm_api_get`, only when no specific tool fits.

## Writing: the rules

Every write tool changes a live system that clients depend on. For each one:

1. Look up the current state first (the client, invoice, domain, record or device).
2. Tell the user exactly what will change: the record, the old value, the new value, and any cost.
3. Wait for a clear yes, then call the tool once. Don't batch several changes behind one yes unless the user listed them.
4. Report what happened, including ids or numbers returned.

### Billing
- Quotes and invoices are created as **drafts**. Nothing is emailed to the client; a person sends it from Invoice Ninja. Say so.
- Build line items from `billing_list_products`: copy `product_key`, `notes`, `price` (as `cost`) and tax fields.
- `billing_update_invoice` / `billing_update_quote`: passing `line_items` replaces every line. Paid, cancelled or reversed invoices can't be edited. If an invoice was already sent, warn that the client has the old version.
- `billing_record_payment` only after the user confirms the money has landed (bank or Redbark). It can't exceed the invoice balance and sends no receipt.
- Search before `billing_create_client` to avoid duplicates. Passing `contacts` to `billing_update_client` replaces the contact list.
- Changing a product's price changes Avera's price list for everyone.
- Hard rule: nothing is ordered for a client until full payment is made.

### Domains
- `domains_register` and `domains_renew` **spend Synergy credit** and can't be undone. Before either: `domains_check_availability` (register), `domains_pricing`, `domains_account_balance`, then confirm domain, years and price.
- `.au` registrations need the client's legal name and ABN/ACN (`au_eligibility`). Phone numbers use `+61.3XXXXXXXX` format.
- DNS record tools only work for domains on Synergy DNS. Avera's own averaco.com.au and some client domains use Cloudflare instead. Check `domains_info` (dnsConfig 4 = Synergy DNS hosting).
- `domains_update_nameservers` and deleting records can take a website or email offline. Make sure the new DNS is ready first.
- `domains_get_auth_code` returns the transfer code. Only fetch it for a transfer the user asked for; don't save it anywhere.
- Login errors: run `domains_diagnostics` and report the outbound IP and result.

### RMM
- **Reboots, patch installs and scripts interrupt people.** Check `rmm_get_device` (who's logged in, last contact) and confirm timing. Business hours for a childcare centre or office are usually a bad time.
- `rmm_run_script` runs existing NinjaOne scripts only. Use `rmm_list_scripts` to get the id, and tell the user what the script does before running it.
- Patch scans are harmless; patch installs may reboot depending on policy.
- Moving a device to another policy (`rmm_update_device`) changes its patching and monitoring.
- New client: `rmm_create_organization` with `node_approval_mode: MANUAL` unless told otherwise; approve devices with `rmm_approve_devices`.

## General

- **Client data stays in the work.** Don't copy balances, device lists or auth codes into the company brain. Save decisions and context, not raw records.
- **Errors:** `Upstream 401/403` usually means an expired token on the server. Report it and stop; don't retry in a loop.
- **Connector URLs are secrets.** Each contains an access key. Never paste one anywhere. Keys are rotated in Railway (project "Avera MCP").
- For how Invoice Ninja features work, use `invoice-ninja-knowledge`; for invoice designs, `invoice-ninja-designs`.
