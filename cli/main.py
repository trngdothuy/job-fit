import argparse
from core.parser import read_text
from core.scoring import analyze_resume, generate_cover_letter

def main():
    parser = argparse.ArgumentParser(prog="jobfit")
    sub = parser.add_subparsers(dest="command")
    
    analyze = sub.add_parser("analyze")
    analyze.add_argument("resume")
    analyze.add_argument("job")
    
    cover = sub.add_parser("cover")
    cover.add_argument("resume")
    cover.add_argument("job")
    
    args = parser.parse_args()
    
    if args.command == "analyze":
        resume_text = read_text(args.resume)
        job_text = read_text(args.job)
        result = analyze_resume(resume_text, job_text)
        print(result)
        
    elif args.command == "cover":
        resume_text = read_text(args.resume)
        job_text = read_text(args.job)
        letter = generate_cover_letter(resume_text, job_text)
        with open("cover_letter.md", "w") as f:
            f.write(letter)
        print("Cover letter saved to cover_letter.md")
        
    else:
        parser.print_help()
        

if __name__ == "__main__":
    main()
    
    