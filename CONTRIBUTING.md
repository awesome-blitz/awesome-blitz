# Contributing

Thanks for helping. To add an entry:

1. Pick the section that fits and add one line, in this form:

   ```markdown
   - [Name](https://example.com/) - What it is, in plain words.
   ```

   - The description starts with a capital letter and ends with a full stop.
   - No marketing words, no emoji, no star counts.
   - Mention the licence only where it matters (for example "under the zlib licence").
   - Use the canonical URL: https, and the address the link finally lands on after redirects.

2. The link must answer today: a working project page or repository, not a parked domain,
   a "for sale" page or an empty repository. Something famous that is gone can go under
   [Preserved](README.md#preserved) as an Internet Archive copy.

3. Add a line for each new link to [`titles.tsv`](titles.tsv): the URL, a TAB, and a stable
   part of the page's current `<title>` (for a GitHub repository, `owner/name`). If the site
   works for people but times out for GitHub's runners, add a TAB and `blocks-ci`.

4. Check it before you open the pull request:

   ```sh
   python .github/check_titles.py titles.tsv README.md
   ```

One pull request per entry is easiest to review. By contributing you agree that your
work is released under [CC0 1.0](LICENSE).
