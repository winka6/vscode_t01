"""
학생 점수 관리 애플리케이션 (SQLite 버전)
SQLite 데이터베이스를 사용하여 번호, 이름, 점수를 저장합니다.
"""

import sqlite3
import os


class StudentManager:
    """SQLite를 사용한 학생 정보 관리 클래스"""
    
    def __init__(self, db_name="student_scores.db"):
        """데이터베이스 초기화"""
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_table()
    
    def connect(self):
        """데이터베이스 연결"""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
            print(f"✅ 데이터베이스 '{self.db_name}' 연결됨")
        except sqlite3.Error as e:
            print(f"❌ 데이터베이스 연결 오류: {e}")
    
    def create_table(self):
        """학생 정보 테이블 생성"""
        try:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    number TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    score REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"❌ 테이블 생성 오류: {e}")
    
    def add_student(self):
        """새로운 학생 정보 입력 및 저장"""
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
                score_float = float(score)
            except ValueError:
                print("❌ 점수는 숫자여야 합니다.")
                return
            
            # 데이터베이스에 삽입
            self.cursor.execute(
                "INSERT INTO students (number, name, score) VALUES (?, ?, ?)",
                (number, name, score_float)
            )
            self.conn.commit()
            print(f"✅ {name} 학생 정보가 저장되었습니다.")
        
        except sqlite3.IntegrityError:
            print("❌ 같은 번호의 학생이 이미 존재합니다.")
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
    
    def view_students(self):
        """저장된 모든 학생 정보 조회"""
        print("\n=== 저장된 학생 정보 ===")
        
        try:
            self.cursor.execute("SELECT number, name, score FROM students ORDER BY number")
            rows = self.cursor.fetchall()
            
            if not rows:
                print("저장된 학생 정보가 없습니다.")
                return
            
            print(f"{'번호':<10} {'이름':<15} {'점수':<10}")
            print("-" * 35)
            
            for row in rows:
                number, name, score = row
                print(f"{number:<10} {name:<15} {score:<10.1f}")
            
            print(f"\n총 {len(rows)}명의 학생 정보")
        
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
    
    def search_student(self):
        """특정 학생 정보 검색"""
        print("\n=== 학생 검색 ===")
        
        try:
            search_type = input("검색 방식을 선택하세요 (1: 번호, 2: 이름): ").strip()
            
            if search_type == "1":
                number = input("번호를 입력하세요: ").strip()
                self.cursor.execute(
                    "SELECT number, name, score FROM students WHERE number = ?",
                    (number,)
                )
            elif search_type == "2":
                name = input("이름을 입력하세요: ").strip()
                self.cursor.execute(
                    "SELECT number, name, score FROM students WHERE name LIKE ?",
                    (f"%{name}%",)
                )
            else:
                print("❌ 잘못된 선택입니다.")
                return
            
            rows = self.cursor.fetchall()
            
            if not rows:
                print("❌ 검색 결과가 없습니다.")
                return
            
            print(f"\n{'번호':<10} {'이름':<15} {'점수':<10}")
            print("-" * 35)
            
            for row in rows:
                number, name, score = row
                print(f"{number:<10} {name:<15} {score:<10.1f}")
        
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
    
    def update_student(self):
        """학생 정보 수정"""
        print("\n=== 학생 정보 수정 ===")
        
        try:
            number = input("수정할 학생의 번호를 입력하세요: ").strip()
            
            # 학생 존재 확인
            self.cursor.execute("SELECT name, score FROM students WHERE number = ?", (number,))
            student = self.cursor.fetchone()
            
            if not student:
                print("❌ 해당 학생을 찾을 수 없습니다.")
                return
            
            print(f"현재 정보: {student[0]} (점수: {student[1]})")
            
            print("\n수정할 항목을 선택하세요 (1: 이름, 2: 점수, 3: 둘 다)")
            choice = input("선택: ").strip()
            
            if choice == "1":
                new_name = input("새로운 이름을 입력하세요: ").strip()
                self.cursor.execute(
                    "UPDATE students SET name = ? WHERE number = ?",
                    (new_name, number)
                )
                print("✅ 이름이 수정되었습니다.")
            
            elif choice == "2":
                new_score = input("새로운 점수를 입력하세요: ").strip()
                try:
                    new_score_float = float(new_score)
                    self.cursor.execute(
                        "UPDATE students SET score = ? WHERE number = ?",
                        (new_score_float, number)
                    )
                    print("✅ 점수가 수정되었습니다.")
                except ValueError:
                    print("❌ 점수는 숫자여야 합니다.")
                    return
            
            elif choice == "3":
                new_name = input("새로운 이름을 입력하세요: ").strip()
                new_score = input("새로운 점수를 입력하세요: ").strip()
                try:
                    new_score_float = float(new_score)
                    self.cursor.execute(
                        "UPDATE students SET name = ?, score = ? WHERE number = ?",
                        (new_name, new_score_float, number)
                    )
                    print("✅ 정보가 수정되었습니다.")
                except ValueError:
                    print("❌ 점수는 숫자여야 합니다.")
                    return
            else:
                print("❌ 잘못된 선택입니다.")
                return
            
            self.conn.commit()
        
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
    
    def delete_student(self):
        """학생 정보 삭제"""
        print("\n=== 학생 정보 삭제 ===")
        
        try:
            number = input("삭제할 학생의 번호를 입력하세요: ").strip()
            
            # 학생 존재 확인
            self.cursor.execute("SELECT name FROM students WHERE number = ?", (number,))
            student = self.cursor.fetchone()
            
            if not student:
                print("❌ 해당 학생을 찾을 수 없습니다.")
                return
            
            confirm = input(f"'{student[0]}' 학생을 정말 삭제하시겠습니까? (y/n): ").strip().lower()
            
            if confirm != 'y':
                print("❌ 삭제가 취소되었습니다.")
                return
            
            self.cursor.execute("DELETE FROM students WHERE number = ?", (number,))
            self.conn.commit()
            print(f"✅ {student[0]} 학생 정보가 삭제되었습니다.")
        
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
    
    def show_statistics(self):
        """학생 점수 통계 표시"""
        print("\n=== 점수 통계 ===")
        
        try:
            self.cursor.execute("SELECT COUNT(*) FROM students")
            count = self.cursor.fetchone()[0]
            
            if count == 0:
                print("저장된 학생 정보가 없습니다.")
                return
            
            self.cursor.execute("SELECT AVG(score) FROM students")
            avg_score = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT MAX(score) FROM students")
            max_score = self.cursor.fetchone()[0]
            
            self.cursor.execute("SELECT MIN(score) FROM students")
            min_score = self.cursor.fetchone()[0]
            
            print(f"총 학생 수: {count}명")
            print(f"평균 점수: {avg_score:.2f}")
            print(f"최고 점수: {max_score:.1f}")
            print(f"최저 점수: {min_score:.1f}")
        
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
    
    def close(self):
        """데이터베이스 연결 종료"""
        if self.conn:
            self.conn.close()
            print("✅ 데이터베이스 연결 종료됨")


def main():
    """메인 메뉴"""
    manager = StudentManager()
    
    print("=" * 40)
    print("   학생 점수 관리 애플리케이션")
    print("      (SQLite 데이터베이스 버전)")
    print("=" * 40)
    
    while True:
        print("\n[메뉴]")
        print("1. 학생 정보 입력")
        print("2. 모든 학생 정보 조회")
        print("3. 학생 정보 검색")
        print("4. 학생 정보 수정")
        print("5. 학생 정보 삭제")
        print("6. 점수 통계 보기")
        print("7. 종료")
        
        choice = input("\n선택하세요 (1-7): ").strip()
        
        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            manager.search_student()
        elif choice == "4":
            manager.update_student()
        elif choice == "5":
            manager.delete_student()
        elif choice == "6":
            manager.show_statistics()
        elif choice == "7":
            print("프로그램을 종료합니다.")
            manager.close()
            break
        else:
            print("❌ 잘못된 선택입니다. 1-7 사이의 숫자를 입력하세요.")


if __name__ == "__main__":
    main()
