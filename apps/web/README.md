# Academy web prototype

Next.js prototype of the course site specified in `curriculum/11-platform-and-production.md` section 2: storefront, programme sales pages, member library, course player, knowledge checks and the AI tutor panel. All lesson content comes from the curriculum files.

## Run it

```bash
cd apps/web
npm install
npm run content      # regenerate content/*.json from ../../curriculum
npm run build
npm start            # http://localhost:3000
```

The AI tutor calls the Anthropic API from `app/api/tutor/route.ts`. Without `ANTHROPIC_API_KEY` set on the server it shows a "not connected" notice. `TUTOR_MODEL` overrides the model.

## What is real and what is a placeholder

| Part | State |
|---|---|
| Programme pages, lesson outline, transcripts, exercises, knowledge checks | Real curriculum content |
| Knowledge check answers | Held server-side in `content/answers.json` and released by `/api/check` only after every question has an answer |
| AI tutor | Working API route; needs a key |
| Lecture video | Placeholder frame until videos are produced |
| Accounts, payments, progress | Not built. Progress is stored in the browser (`localStorage`) for the prototype |
| Prices | Not set; the enrolment section shows the planned plan structure only |

## Routes

| Route | Page |
|---|---|
| `/` | Storefront home |
| `/programmes/software-engineering`, `/programmes/ai-engineering` | Programme sales pages with full curriculum outline |
| `/dashboard` | Member library: continue card, programme progress, competencies |
| `/learn/{module}/{lesson}` | Course player, for example `/learn/ai06/05` |

Screenshots are in `screenshots/`.
