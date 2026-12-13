"""Reusable utility to clone a base .docx CV and tailor its headline, profile, and skills."""

import argparse
import os
import docx


def replace_paragraph_text(paragraph, new_text: str) -> None:
    """Replace paragraph text while preserving the formatting of its first run."""
    if paragraph.runs:
        paragraph.runs[0].text = new_text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.text = new_text


def tailor_cv(
    base_cv_path: str,
    output_path: str,
    headline_from: str | None = None,
    headline_to: str | None = None,
    profile_index: int = 3,
    profile_text: str | None = None,
    skills_index: int = 5,
    skills_text: str | None = None,
) -> str:
    """Create a tailored copy of a .docx CV without modifying the original file."""
    doc = docx.Document(base_cv_path)

    if headline_from and headline_to:
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        if headline_from in p.text:
                            replace_paragraph_text(
                                p, p.text.replace(headline_from, headline_to)
                            )

    if profile_text is not None and 0 <= profile_index < len(doc.paragraphs):
        replace_paragraph_text(doc.paragraphs[profile_index], profile_text)

    if skills_text is not None and 0 <= skills_index < len(doc.paragraphs):
        replace_paragraph_text(doc.paragraphs[skills_index], skills_text)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    doc.save(output_path)
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Tailor a base .docx CV for a target role.")
    parser.add_argument("--base-cv", required=True, help="Path to the base .docx CV")
    parser.add_argument("--output", required=True, help="Output path for the tailored .docx CV")
    parser.add_argument("--headline-from", help="Original headline text in header table")
    parser.add_argument("--headline-to", help="Target headline text in header table")
    parser.add_argument("--profile-index", type=int, default=3, help="Paragraph index of profile summary")
    parser.add_argument("--profile", help="New tailored profile summary text")
    parser.add_argument("--skills-index", type=int, default=5, help="Paragraph index of primary skills line")
    parser.add_argument("--skills", help="New tailored primary skills text")

    args = parser.parse_args()
    saved = tailor_cv(
        base_cv_path=args.base_cv,
        output_path=args.output,
        headline_from=args.headline_from,
        headline_to=args.headline_to,
        profile_index=args.profile_index,
        profile_text=args.profile,
        skills_index=args.skills_index,
        skills_text=args.skills,
    )
    print(f"Tailored CV saved to: {saved}")


if __name__ == "__main__":
    main()
