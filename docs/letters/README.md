# Add a letter

[Create a Markdown file](https://github.com/KubaFracek/historical-cipher-decipherment-lab/new/main/docs/letters) in this directory. Use a short name such as `1771-letter-from-pera.md`. Start with a heading.

```markdown
# Letter from Pera

Archive, collection, shelfmark and date.

Describe the document and cite the source.
```

The [catalogue](../../README.md#letters) uses the first level-one heading in the first 30 lines. Without a heading it uses the filename. A four-digit year at the start of the filename sets the date. If the date is uncertain, omit it and the letter appears under **Undated**. An optional line such as `<!-- year: 1771 -->` or `<!-- year: undated -->` near the top overrides the filename.

Push the file to `main` or merge a pull request. [GitHub Actions](https://github.com/KubaFracek/historical-cipher-decipherment-lab/actions/workflows/catalogue.yml) updates the list, total and README checksum. A rename or deletion updates the same index. Subdirectories are supported. Files named `README.md` and dotfiles are ignored.

Keep one file per publication. Existing publications in the detailed register appear automatically. Avoid creating a second card for them. The index does not assign reading percentages or editorial status.

## Local preview

Run these commands from the repository root with Python 3.10 or later.

```sh
python scripts/test_catalogue.py
python scripts/catalogue.py
python scripts/catalogue.py --check
```
