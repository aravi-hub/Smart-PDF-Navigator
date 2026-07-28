import fitz
from pathlib import Path


def load_multiple_pdfs(files):

    documents = []


    for file in files:

        pdf_bytes = file.read()


        if not pdf_bytes:

            raise ValueError(
                f"Empty PDF file: {file.name}"
            )


        pdf = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )


        pdf_name = Path(
            file.name
        ).name



        for page_number in range(
            len(pdf)
        ):

            page = pdf.load_page(
                page_number
            )


            text = page.get_text()


            if text.strip():

                documents.append(

                    {
                        "text": text,

                        "metadata":
                        {
                            "pdf_name": pdf_name,

                            "page": page_number + 1
                        }
                    }

                )


        pdf.close()


    return documents
