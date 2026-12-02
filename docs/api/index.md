# Get an incident

**Synthetic API reference · Northstar Status**

This fictional status-monitoring API has no live server. The brief: turn a hurried handoff into a reference an integration developer can use to construct a request and handle failures. The [OpenAPI contract](openapi.json) defines the behavior for this exercise.

## Before

> **Incident details**
>
> For retrieving the current details, a GET is done against `/v1/incidents/{incident_id}`. The incident ID is given in the path and the authorization token needs to be provided as Bearer. The incident info is returned, including the status and the time it was opened. If the ID format is bad, the request is invalid. An incident that is missing or not visible will not be found. If the request gets rate limited, it should be retried later according to the header.

## After

Use `GET /v1/incidents/{incident_id}` to retrieve one incident's title, current status, and opening time. Authenticate with a bearer token for the workspace that owns the incident.

### Request

| Name | Location | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `incident_id` | Path | String | Yes | Incident ID. Use `inc_` followed by exactly eight lowercase letters or digits, such as `inc_ab12cd34`. |
| `Authorization` | Header | String | Yes | Include `Bearer` followed by a space and your workspace API token. |

```bash
curl --include https://api.northstar.example/v1/incidents/inc_ab12cd34 \
  --header "Authorization: Bearer $NORTHSTAR_TOKEN"
```

`NORTHSTAR_TOKEN` represents a workspace API token. The `.example` address is illustrative, so this command won't reach a live service.

### Successful response

`200 OK` returns an incident as JSON:

```json
{
  "id": "inc_ab12cd34",
  "title": "Elevated checkout errors",
  "status": "monitoring",
  "opened_at": "2025-03-19T14:10:00Z"
}
```

| Field | Type | Description |
| --- | --- | --- |
| `id` | String | Incident ID. |
| `title` | String | Human-readable incident title. |
| `status` | String | One of `investigating`, `identified`, `monitoring`, or `resolved`. |
| `opened_at` | String | Time the incident opened, as a timestamp in [RFC 3339 format](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |

### Error responses

Errors return JSON with a machine-readable `code` and a human-readable `message`. Use `code`, not `message`, to branch in an integration.

| HTTP status | `code` | What to do |
| --- | --- | --- |
| `400 Bad Request` | `invalid_incident_id` | Correct the ID format, then retry. |
| `401 Unauthorized` | `unauthenticated` | Supply a valid workspace API token, then retry. The response includes a `WWW-Authenticate` bearer challenge. |
| `404 Not Found` | `incident_not_found` | Check the ID and workspace. The same status covers a missing incident and an incident outside your workspace. |
| `429 Too Many Requests` | `rate_limited` | Wait the number of seconds in the `Retry-After` response header before trying again. |

## Editorial notes

- **Expose the contract.** Replace “the incident info” with exact field names, allowed status values, and one complete JSON example. The schema supplies the semantics; the edit doesn't add behavior.
- **Make the recovery step explicit.** “Retried later” becomes a concrete wait measured in seconds. Keep malformed IDs, failed authentication, and missing or inaccessible incidents separate. Don't imply that a `404` reveals whether the incident exists.
- **Use direct language.** Replace “a GET is done” with “Use `GET`” so the action appears first. See Google's [active voice guidance](https://developers.google.com/style/active-voice).
- **Help readers scan.** Use sentence-case headings and code formatting for exact identifiers, following Google's [headings](https://developers.google.com/style/headings) and [code in text](https://developers.google.com/style/code-in-text) guidance.

**Review evidence.** The contract passed OpenAPI validation. The example checks cover five response bodies, the path ID, and both response headers. This exercise didn’t send requests to a live API.
