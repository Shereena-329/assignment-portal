
import os

teacher_path = r'C:\Users\aksha\OneDrive\Desktop\project (1)\project\assignmentportal\portal\templates\portal\teacher_dashboard.html'
student_path = r'C:\Users\aksha\OneDrive\Desktop\project (1)\project\assignmentportal\portal\templates\portal\student_dashboard.html'

def fix_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix teacher dashboard specific multiline tag issues
    # We want to replace newlines inside {{ ... }} with spaces, roughly.
    # But specifically targeting the lines we know are broken.
    
    # Normalize line endings
    lines = content.splitlines()
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Check if line ends with {{ or part of a tag start and next line continues it
        if '{{' in line and '}}' not in line:
            # Join with next line
            if i + 1 < len(lines):
                next_line = lines[i+1].strip()
                combined = line + ' ' + next_line
                new_lines.append(combined)
                i += 2
                continue
        
        new_lines.append(line)
        i += 1
    
    # Also do a simpler string replacement for the known problematic blocks just in case logic missed
    full_text = '\n'.join(new_lines)
    
    # Fix for teacher dashboard
    full_text = full_text.replace('{{ \n              assignment.student.username|default:assignment.student_name }}', '{{ assignment.student.username|default:assignment.student_name }}')
    full_text = full_text.replace('{{\n              assignment.student.username|default:assignment.student_name }}', '{{ assignment.student.username|default:assignment.student_name }}')
    
    # Fix for date
    full_text = full_text.replace('{{ \n            assignment.submitted_at|date:"M d, Y H:i" }}', '{{ assignment.submitted_at|date:"M d, Y H:i" }}')
    full_text = full_text.replace('{{\n            assignment.submitted_at|date:"M d, Y H:i" }}', '{{ assignment.submitted_at|date:"M d, Y H:i" }}')

    # Fix for due date
    full_text = full_text.replace('{{ assignment.task.due_date|date:"M d"\n            }}', '{{ assignment.task.due_date|date:"M d" }}')
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(full_text)
    print(f"Fixed {path}")

try:
    fix_file(teacher_path)
    fix_file(student_path)
except Exception as e:
    print(f"Error: {e}")
