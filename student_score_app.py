"""
학생 점수 관리 애플리케이션
번호, 이름, 점수를 입력받아 텍스트 파일로 저장합니다.
"""

import os


def add_student():
    """새로운 학생 정보를 입력받고 파일에 저장"""
    print("\n=== 학생 정보 입력 ===")
    
    try:
        number = input("번호를 입력하세요: ").strip()
        name = input("이름을 입력하세요: ").strip()
        score = input("점수를 입력하세요: ").strip()
        
        if not number or not name or not score:
            print("❌ 모든 필드를 입력해주세요.")
            return
        
        # 점수가 숫자인지 확인
        try:
            float(score)
        except ValueError:
            print("❌ 점수는 숫자여야 합니다.")
            return
        
        # 파일에 추가
        with open("student_scores.txt", "a", encoding="utf-8") as f:
            f.write(f"{number},{name},{score}\n")
        
        print(f"✅ {name} 학생 정보가 저장되었습니다.")
    
    except Exception as e:
        print(f"❌ 오류 발생: {e}")


def view_students():
    """저장된 모든 학생 정보 조회"""
    print("\n=== 저장된 학생 정보 ===")
    
    if not os.path.exists("student_scores.txt"):
        print("저장된 학생 정보가 없습니다.")
        return
    
    try:
        with open("student_scores.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        if not lines:
            print("저장된 학생 정보가 없습니다.")
            return
        
        print(f"{'번호':<10} {'이름':<15} {'점수':<10}")
        print("-" * 35)
        
        for line in lines:
            parts = line.strip().split(",")
            if len(parts) == 3:
                number, name, score = parts
                print(f"{number:<10} {name:<15} {score:<10}")
    
    except Exception as e:
        print(f"❌ 오류 발생: {e}")


def delete_student():
    """특정 학생 정보 삭제"""
    print("\n=== 학생 정보 삭제 ===")
    
    if not os.path.exists("student_scores.txt"):
        print("저장된 학생 정보가 없습니다.")
        return
    
    try:
        target_name = input("삭제할 학생 이름을 입력하세요: ").strip()
        
        with open("student_scores.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        new_lines = [line for line in lines if target_name not in line]
        
        if len(new_lines) == len(lines):
            print("❌ 해당 학생을 찾을 수 없습니다.")
            return
        
        with open("student_scores.txt", "w", encoding="utf-8") as f:
            f.writelines(new_lines)
        
        print(f"✅ {target_name} 학생 정보가 삭제되었습니다.")
    
    except Exception as e:
        print(f"❌ 오류 발생: {e}")


def main():
    """메인 메뉴"""
    print("=" * 40)
    print("   학생 점수 관리 애플리케이션")
    print("=" * 40)
    
    while True:
        print("\n[메뉴]")
        print("1. 학생 정보 입력")
        print("2. 저장된 학생 정보 조회")
        print("3. 학생 정보 삭제")
        print("4. 종료")
        
        choice = input("\n선택하세요 (1-4): ").strip()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("프로그램을 종료합니다.")
            break
        else:
            print("❌ 잘못된 선택입니다. 1-4 사이의 숫자를 입력하세요.")


if __name__ == "__main__":
    main()
