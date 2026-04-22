from django.shortcuts import render
from .forms import UploadForm
from .models import Resume, JobDescription

# utils
from .utils import (
    extract_text_from_pdf,
    clean_text_nltk,
    process_text_spacy,
    extract_entities,
    calculate_similarity
)


def home(request):
    return render(request, 'home.html')


def upload(request):
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)

        if form.is_valid():
            resume_files = request.FILES.getlist('resume')   # 🔥 MULTIPLE FILES
            jd_file = request.FILES.get('job_description_file')

            if not resume_files or not jd_file:
                return render(request, 'upload.html', {
                    'form': form,
                    'error': 'Upload resumes and job description'
                })

            # ✅ Process JD once
            jd_obj = JobDescription.objects.create(file=jd_file)
            jd_path = jd_obj.file.path

            jd_text = extract_text_from_pdf(jd_path)
            jd_clean = clean_text_nltk(jd_text)
            jd_tokens = process_text_spacy(jd_clean)
            jd_final = " ".join(jd_tokens)

            results = []

            # 🔥 LOOP THROUGH EACH RESUME
            for resume_file in resume_files:
                resume_obj = Resume.objects.create(file=resume_file)
                resume_path = resume_obj.file.path

                resume_text = extract_text_from_pdf(resume_path)
                resume_clean = clean_text_nltk(resume_text)
                resume_tokens = process_text_spacy(resume_clean)
                resume_final = " ".join(resume_tokens)

                score = calculate_similarity(resume_final, jd_final)

                print("Processing:", resume_file.name, "Score:", score)

                results.append({
                    'name': resume_file.name,
                    'score': score
                })

            # ✅ SORT (highest first)
            results = sorted(results, key=lambda x: x['score'], reverse=True)

            print("FINAL RESULTS:", results)

            return render(request, 'upload.html', {
                'results': results,
                'success': True
            })

    return render(request, 'upload.html')