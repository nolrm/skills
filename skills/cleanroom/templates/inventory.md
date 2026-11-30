# Inventory: <system name>

Everything the old system does, observed by running it. One row per item. IDs are stable; scenarios refer to them.

Kinds: route, control, message, permission, api, state, role, entry-point, background (jobs, sockets, timers).

| ID | Kind | Where | What it does | Roles | Observed how | Goldens |
|---|---|---|---|---|---|---|

## Entry points

Every way into the feature from outside it: links, tiles, redirects, bookmarks, emails, other apps.

| ID | From | To | Notes |
|---|---|---|---|

## Not observable

Things you could not see from outside. Each becomes an open question in the spec.
