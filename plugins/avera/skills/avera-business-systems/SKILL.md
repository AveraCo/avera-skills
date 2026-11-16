---
name: avera-business-systems
description: "Looks up live data in Avera's own systems through the internal Avera MCP connectors: current prices, products, client balances, invoices and quotes (Avera Billing), domains and renewals (Avera Domains), client devices and alerts (Avera RMM). Use for \"what do we charge for\", \"is X overdue\", \"when does the domain expire\" or \"which TELC machines are offline\"."
---

# Avera business systems

Avera runs one internal MCP server with a separate connector for each system. All three connectors are read-only. Which connectors a person has depends on their role, so check which ones are available before relying on any of them.

| Connector | Tools start with | Backend | Use it for |
|---|---|---|---|
| Avera Billing | `billing_` | Invoice Ninja | Current prices, products, billing clients, invoices, quotes, recurring invoices, payments |
| Avera Domains | `domains_` | Synergy Wholesale | Domain list, expiry and renewals, domain details, availability, wholesale pricing, account balance |
| Avera RMM | `rmm_` | NinjaOne | Managed client organisations, devices, alerts, installed software, OS patches |

ServiceM8 has its own official connector and isn't part of this server.

## Pricing: Invoice Ninja is the source of truth

- Before quoting any price in an email, proposal or quote, call `billing_list_products` with a `search` term. Use the price it returns.
- Never quote a price from the company brain, an old email or memory without checking it here first. Old rates in the brain are often out of date.
- If no product matches, say so and ask. Don't make up or estimate a price.
- Prices are in AUD. Check the product's tax fields before saying whether a price includes GST.

## Common lookups

- **What a client owes:** `billing_list_clients` (search the name), then `billing_list_invoices` with `client_id` and `state: "unpaid"` or `"overdue"`.
- **What a client was quoted before:** `billing_list_quotes` with `client_id` and `include_line_items: true`.
- **A client's subscriptions:** `billing_list_recurring_invoices` with `client_id`.
- **Upcoming domain renewals:** `domains_list` with `expiring_within_days: 60`.
- **Domain details or registrant problems:** `domains_info`. Avera's own averaco.com.au DNS is on Cloudflare, not Synergy, so `domains_dns_records` only covers domains using Synergy DNS.
- **A client's machines:** `rmm_list_organizations`, then `rmm_list_devices` with `organization_id`. Add `search` for a person's name or a device name.
- **What's wrong right now:** `rmm_list_alerts`, optionally for one organisation.
- **Anything else:** `billing_api_get` (any GET under the Invoice Ninja API) and `rmm_api_get` (any GET under the NinjaOne /v2 API). Use these only when no specific tool fits.

## Rules

- **Read-only.** These connectors can't create, send, change or delete anything. To send an invoice, register or renew a domain, run a script or change a device, draft the steps for a person, or drive the web UI through a browser with the user's confirmation.
- **Client data stays in the work.** Use balances, invoice details and device information to answer the question. Don't copy client financial details or device inventories into the company brain. Save decisions and context there, not raw records.
- **Errors:** an `Upstream 401`/`403` usually means an expired or wrong API token on the server. A Synergy error about IP or auth usually means the server's outbound IP isn't whitelisted. Report the error and stop. Don't retry in a loop.
- **Connector URLs are secrets.** Each URL contains an access key. Never paste one into chat, email, the brain or a skill. If one leaks, the key gets rotated in Railway (project "Avera MCP").
- For how Invoice Ninja features work, use `invoice-ninja-knowledge`. For invoice designs and templates, use `invoice-ninja-designs`.
