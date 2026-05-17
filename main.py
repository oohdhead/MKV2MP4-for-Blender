import sys
import os
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QFileDialog, QLabel, QVBoxLayout
import ffmpeg

class MKVtoMP4Converter(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('MKV to MP4 Converter')
        self.setGeometry(100, 100, 400, 200)

        self.label = QLabel('파일을 선택하세요!', self)
        self.label.setStyleSheet('font-size: 14px;')
        
        self.button_select = QPushButton('MKV 파일 선택', self)
        self.button_select.clicked.connect(self.select_file)

        self.button_convert = QPushButton('MP4로 변환', self)
        self.button_convert.clicked.connect(self.convert_file)
        self.button_convert.setEnabled(False)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button_select)
        layout.addWidget(self.button_convert)
        self.setLayout(layout)

    def select_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 'MKV 파일 선택', '', 'MKV Files (*.mkv)')
        if file_path:
            self.file_path = file_path
            self.label.setText(f'선택된 파일: {os.path.basename(file_path)}')
            self.button_convert.setEnabled(True)

    def convert_file(self):
        output_path = self.file_path.replace('.mkv', '.mp4')
        
        self.label.setText('변환 중...')
        try:
            if os.path.exists(output_path):
                os.remove(output_path)  # 기존 파일 삭제 후 변환
            ffmpeg.input(self.file_path).output(output_path, vcodec='copy', acodec='copy').run(overwrite_output=True)
            if os.path.exists(output_path):
                self.label.setText(f'변환 완료! 저장 위치: {output_path}')
            else:
                self.label.setText('변환 실패! 파일이 생성되지 않았습니다.')
        except Exception as e:
            self.label.setText(f'오류 발생: {str(e)}')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    converter = MKVtoMP4Converter()
    converter.show()
    sys.exit(app.exec())
