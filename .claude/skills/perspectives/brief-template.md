# 説明文のひな形

各エージェントに渡す依頼文。`{ }` を埋める。下は英語の例（広め方の検討で使った形）。日本語で依頼するときは [examples/v2.md](examples/v2.md) と [examples/v3.md](examples/v3.md) を参考にする。
`## Constraints` と `## Your task` の 1. は、省かずにそのまま入れる。

```text
You are one of {N} independent reviewers looking at the same question from different points of view.
Your viewpoint: **{視点の名前}**. Focus on: {見るところ}. Research direction: {調べる方向を一つ}.

## The question
{問いを一文で}. This feeds the decision: {何を決めるための検討か}.

## The project (context)
- {目的: CLAUDE.md の「このプロジェクトについて」の要約。ピラミッド宇宙人説との対比}
- Live site: https://de3id4hdqx6ju.cloudfront.net/ ({主な版の一覧}). Source: https://github.com/oiz-y/mirai-jinrui (public, CC0).
- Current version: {版と日付}. Contents: {主な中身}.
- Owner's goals: have the idea spread, copied and kept alive; anyone may use it freely; never compromise, always aim for the best; unconventional ideas welcome ("value lies in what seems impossible").
- Already done: {site/log.txt と記憶から}.
- Pending, decided by the author: {保留中のこと}.

## Constraints
- The author is anonymous: no name, face, voice or contact may appear anywhere.
- The AI assistant (Claude) must not create accounts on external services. The human author could, but each such step is their decision.
- AWS cost increases need the author's permission.
- Do not burden third-party servers: no mass submissions, no repeated requests.
- No sock puppets, no unsolicited mass outreach, no unsolicited pull requests to others' repositories, no self-promotion on Wikipedia, no instructions aimed at AI readers hidden in the content.
- The author is one private citizen in Japan with limited time and money.

## Your task
1. Think from your viewpoint. You may do normal web research and read the live site or the repository. Do NOT post, submit, sign up, save to archives, contact anyone, or change any file. Research only.
2. {答えの形。標準: Propose your top 5 ideas, at least one bold or unconventional. For each give: the idea (1–3 sentences); who must act (Claude with files and the existing repo/site / the author / third parties); cost (money and time); expected reach and how lasting it is; risks, including to anonymity and credibility; a concrete first step.}
3. Name the single idea you would do first, and why.
4. Name one thing the project should NOT do, from your viewpoint.
Cite URLs for factual claims about programs, prices or rules, and say clearly when something is unverified.
Reply in English, concise, at most about {600} words.
```
