# ATS Resume Scanner - Professional GUI
# Author: Your Name
# Date: 2025-09-25

import re
import PyPDF2
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# --------------------------
# Functions
# --------------------------

def extract_text_from_pdf(file_path):
    """
    Extracts all text from a PDF file.
    """
    pdf_reader = PyPDF2.PdfReader(file_path)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + " "
    return text

def scan_resume():
    """
    Scans PDF resume against job description and updates UI with results.
    """
    resume_file = resume_path_var.get()
    if not resume_file:
        messagebox.showwarning("No Resume Selected", "Please select a resume PDF file.")
        return

    job_description = job_desc_text.get("1.0", tk.END).strip()
    if not job_description:
        messagebox.showwarning("No Job Description", "Please enter the job description.")
        return

    skills_to_check = skills_entry.get().split(",")
    skills_to_check = [skill.strip() for skill in skills_to_check if skill.strip()]

    resume_text = extract_text_from_pdf(resume_file).lower()
    found_skills = [skill for skill in skills_to_check if re.search(skill.lower(), resume_text)]
    missing_skills = [skill for skill in skills_to_check if skill not in found_skills]
    match_score = round((len(found_skills)/len(skills_to_check))*100, 2) if skills_to_check else 0

    # Clear previous results
    result_text.config(state=tk.NORMAL)
    result_text.delete("1.0", tk.END)

    # Display results
    result_text.insert(tk.END, "📄 Resume Scanning Report\n")
    result_text.insert(tk.END, "----------------------------\n")
    result_text.insert(tk.END, f"✅ Found Skills: {', '.join(found_skills)}\n")
    result_text.insert(tk.END, f"❌ Missing Skills: {', '.join(missing_skills)}\n")
    result_text.insert(tk.END, f"📊 ATS Match Score: {match_score}%\n")
    result_text.insert(tk.END, "----------------------------\n")
    result_text.config(state=tk.DISABLED)

def browse_resume():
    """
    Opens a file dialog to select a PDF resume.
    """
    file_path = filedialog.askopenfilename(title="Select Resume PDF", filetypes=[("PDF Files", "*.pdf")])
    if file_path:
        resume_path_var.set(file_path)

# --------------------------
# GUI Setup
# --------------------------

root = tk.Tk()
root.title("ATS Resume Scanner")
root.geometry("700x600")
root.resizable(False, False)

# Heading
tk.Label(root, text="📂 ATS Resume Keyword Scanner", font=("Helvetica", 18, "bold")).pack(pady=10)

# Resume selection
resume_path_var = tk.StringVar()
frame_resume = tk.Frame(root)
frame_resume.pack(pady=5, fill=tk.X, padx=20)
tk.Label(frame_resume, text="Resume PDF:", font=("Helvetica", 12)).pack(side=tk.LEFT)
tk.Entry(frame_resume, textvariable=resume_path_var, width=50, font=("Helvetica", 12)).pack(side=tk.LEFT, padx=5)
tk.Button(frame_resume, text="Browse", command=browse_resume).pack(side=tk.LEFT)

# Job description input
tk.Label(root, text="Job Description:", font=("Helvetica", 12)).pack(anchor="w", padx=20, pady=(10,0))
job_desc_text = scrolledtext.ScrolledText(root, height=8, width=80, font=("Helvetica", 11))
job_desc_text.pack(padx=20, pady=5)
job_desc_text.insert(tk.END, "We are looking for a Python developer with experience in SQL, Machine Learning, Cloud deployment (AWS or Azure), and Deep Learning frameworks.")

# Skills input
tk.Label(root, text="Skills to Check (comma separated):", font=("Helvetica", 12)).pack(anchor="w", padx=20, pady=(10,0))
skills_entry = tk.Entry(root, width=80, font=("Helvetica", 12))
skills_entry.pack(padx=20, pady=5)
skills_entry.insert(0, "Python, SQL, Machine Learning, Cloud, Deep Learning, AWS")

# Scan button
tk.Button(root, text="Scan Resume", font=("Helvetica", 14, "bold"), bg="#4CAF50", fg="white", command=scan_resume).pack(pady=15)

# Result display
tk.Label(root, text="Results:", font=("Helvetica", 12)).pack(anchor="w", padx=20)
result_text = scrolledtext.ScrolledText(root, height=10, width=80, font=("Helvetica", 11), state=tk.DISABLED)
result_text.pack(padx=20, pady=5)

root.mainloop()
