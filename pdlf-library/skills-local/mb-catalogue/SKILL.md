---
name: mb-catalogue
description: Keeps the catalogue, the links, the topics and the search words level with the documents on the disk, and proves it by count. For the Librarian only.
---
# mb-catalogue

The catalogue is made by `python3 /mnt/c/mybizz/scripts/catalogue.py` from the files, at every use. Nobody writes an entry. What you keep is what the files must say for it to be complete: the Links section of each document.

## After documents were created, changed, moved or removed

1. `catalogue.py show DOCUMENT` for each one, in one message.
2. Read the document. Its section `## Links` is the last one and holds:
   - the kinds that apply, one line each: `- **Governs:**`, `- **Uses:**`, `- **Built from:**`, `- **Tested by:**`, `- **Varies:**`, `- **Implements:**`, `- **Supersedes:**`. "Governs" names the documents that this one must obey;
   - `- **Topics:**`, one to four, from the list in `/mnt/c/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md`. No other word.
3. Write a new link as `[[source-id:page-name]]`. The save writes it in its full form.
4. Add a link only when it leads an agent to something the document needs. Add one wherever an extract needed a document that no link reached.
5. Never write `doc-id`, `updated`, `type`, `tags` or `aliases`. The save writes them.
6. A document that was removed or moved: open the documents that `show` lists under "links to it", and correct each.

## At a planned stop

1. `catalogue.py prove`. It must end with `PROVED`. A fault is corrected at its cause.
2. `catalogue.py gaps`. Give each document without a topic its Links section. A link to nothing is corrected. A document that no other links to gets a link where one is due, and is otherwise left.

## When a search failed because of its wording

Add the word to the table "The words" in `/mnt/c/dev/project-library-global/specifications-global/spec-search-lexicon.md`: left the everyday word, right the word the documents hold. Prove the right-hand word with `catalogue.py find` first.

## Where a folder may not be written

A project's workspace may write in the project and in `project-library-global`, and you may correct a document of PDLF or Mybizz-OS at its source: right for all five applications, without a project's name or facts. Prepare any other file whole in the step's `outside\` folder and name it to the Controller, who has it put in place at the planned stop.

## Answer

Each document you changed, with the change in one line; the last line of `prove`; what could not be done and why.

## A document outside the documentation repositories

`map-links.py` answers `no such document in the documentation repositories`. The catalogue does not hold that document, and that is no fault. Check its Links section against the files it names, report it as not catalogued, and go on.
