# ShinAPI for Dify

Search Japanese web pages from a Dify agent, chatflow or workflow. Each result is a passage as its publisher wrote it,
with the publisher, the URL, the dates and the credit line to show, so an answer can cite it.

Only pages written in Japanese are indexed, so the query is written in Japanese. A user may ask in any language: the
agent writes the query in Japanese and answers in the user's language, as the tool's description tells it.

## Set it up

1. Make an API key at [console.shinapi.com](https://console.shinapi.com).
2. Install ShinAPI from the marketplace, open its settings and paste the key. Dify checks the key by making one search,
   charged as any other.
3. Add the tool **Search Japanese sites** to an agent, or as a node of a workflow.

## What it takes

| Parameter | |
|---|---|
| `query` | The question or keywords, written in Japanese. |
| `max_results` | The most results to return, one a document, 1 to 32; 8 when left out. |
| `include_domains` | Hosts to search alone, such as `nta.go.jp`, separated by commas. |
| `exclude_domains` | Hosts to leave out, such as `example.co.jp`, separated by commas. |
| `exclude_text` | Phrases to leave out, separated by commas. |

## What it answers

The tool answers with ShinAPI's response as JSON, in the node's `json` output:

- `outcome`: `answered`, `no_match_in_scope` (no passage answers the query as asked) or `out_of_scope` (the index holds
  nothing on it, so a general search is the place to ask).
- `hint`: `ask_in_japanese` where the query was a sentence in another language that found nothing, so it is asked again
  in Japanese; null otherwise.
- `incomplete`: true when part of the index did not answer in time, so the search is worth asking again.
- `results`: one a document, each with its `title`, `url`, `publisher`, `published_at`, `last_changed_at`, `licence`,
  `attribution`, its best passage as `text` and the next as `more_text`.

The full reference is at [docs.shinapi.com](https://docs.shinapi.com).

## Source and contact

The source is at [github.com/ShinAPISearch/dify-plugin](https://github.com/ShinAPISearch/dify-plugin). Write to
[support@shinapi.com](mailto:support@shinapi.com) with a question or a fault, and give the `request_id` of the search.
