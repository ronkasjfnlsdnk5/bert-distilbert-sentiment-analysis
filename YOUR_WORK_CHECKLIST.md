# Your work before submission

The project files are prepared, but the following actions require your own accounts, computer, and verification.

## A. Before coding
- [ ] Put your real name(s), course, section, and instructor in the report and slides.
- [ ] Show the two research papers and proposed task to your instructor and get approval.
- [ ] Read both papers' abstracts, methods, and conclusions so you can explain them.

## B. Run and verify the models
- [ ] Extract the ZIP.
- [ ] Install Python 3.10+ and dependencies from `evaluation/requirements.txt`.
- [ ] Run `python evaluate.py --max_samples 0 --output results.json` inside `evaluation/`.
- [ ] Save the generated `results.json`.
- [ ] Record CPU/GPU, operating system, Python/PyTorch/Transformers versions, and batch size.
- [ ] Replace every `[FILL AFTER RUN]` field in the report with measured results.
- [ ] Do not invent or estimate metrics if the run fails.

## C. Hugging Face deployment
- [ ] Create/sign in to your own Hugging Face account.
- [ ] Create a public Gradio Space.
- [ ] Upload `space/app.py` and `space/requirements.txt` to the Space root.
- [ ] Wait until the Space is running; test several sentences.
- [ ] Open "Use via API" and verify the `/predict` endpoint.
- [ ] Copy the real Space ID/URL into your report and frontend `.env`.
- [ ] Never publish an access token in source code or GitHub.

## D. Website deployment
- [ ] Install Node.js.
- [ ] In `frontend/`, run `npm install`.
- [ ] Copy `.env.example` to `.env` and set `VITE_SPACE_ID=your-name/your-space`.
- [ ] Run `npm run dev` and test the website locally.
- [ ] Confirm the browser displays API results, loading state, and errors correctly.
- [ ] Publish the frontend using a hosting account and add the real URL to the report.

## E. Final submission
- [ ] Finish the report and export/submit the final PDF after replacing placeholders.
- [ ] Finish slides with measured results and your screenshots.
- [ ] Record your own 2–3 minute MP4 demo.
- [ ] Add the GitHub repository URL, Hugging Face Space URL, and live website URL.
- [ ] Rehearse explaining every code file and every metric.

## What I prepared for you
- Research paper comparison draft and verified reference list.
- Evaluation Python script and Jupyter notebook.
- Hugging Face Gradio API app.
- Three.js frontend with live API integration code.
- 6–10 page report draft PDF and editable Markdown source.
- 10-slide PowerPoint draft.
- 2–3 minute demo script and deployment README.

## Important distinction
A local project folder is not the same as a live deployment. The Hugging Face Space, public website, GitHub repository, measured experiment results, and recorded video cannot honestly be marked complete until you perform and verify those steps with your accounts and machine.
