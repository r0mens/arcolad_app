import wave
import numpy as np
from scipy.io import wavfile

# Словарь кодов Морзе с поддержкой кириллицы
MORSE_CODE_DICT = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
    '--..': 'Z', '-----': '0', '.----': '1', '..---': '2',
    '...--': '3', '....-': '4', '.....': '5', '-....': '6',
    '--...': '7', '---..': '8', '----.': '9',
    '.-': 'А', '-...': 'Б', '.--': 'В', '--.': 'Г', '-..': 'Д',
    '.': 'Е', '...-': 'Ж', '--..': 'З', '..': 'И', '.---': 'Й',
    '-.-': 'К', '.-..': 'Л', '--': 'М', '-.': 'Н', '---': 'О',
    '.--.': 'П', '.-.': 'Р', '...': 'С', '-': 'Т', '..-': 'У',
    '..-.': 'Ф', '....': 'Х', '-.-.': 'Ц', '---.': 'Ч', '----': 'Ш',
    '--.-': 'Щ', '.--.-': 'Ъ', '-.--': 'Ы', '-..-': 'Ь', '..--': 'Э',
    '..-..': 'Ю', '.-.-.': 'Я'
}

def process_audio(file_path):
    # Чтение аудиофайла
    sample_rate, audio_data = wavfile.read(file_path)
    
    # Проверяем, стерео это или моно, и выбираем только один канал
    if len(audio_data.shape) > 1:  # Стереозвук
        audio_data = audio_data[:, 0]  # Берем только левый канал
    
    # Нормализация данных
    audio_data = audio_data / np.max(np.abs(audio_data))
    
    # Порог для определения сигналов
    threshold = 0.02
    
    # Список для длительностей сигналов и пауз
    durations = []
    is_signal = False
    current_duration = 0

    for sample in audio_data:
        if abs(sample) > threshold:
            if not is_signal:
                is_signal = True
                if current_duration > 0:
                    durations.append(('pause', current_duration))
                current_duration = 0
            current_duration += 1
        else:
            if is_signal:
                is_signal = False
                if current_duration > 0:
                    durations.append(('signal', current_duration))
                current_duration = 0
            current_duration += 1

    return durations, sample_rate


def decode_morse(durations, sample_rate):
    # Определяем длительности для точек, тире и пауз
    dot_duration = sample_rate // 10  # Пример: точка = 0.1 сек
    dash_duration = sample_rate // 3  # Пример: тире = 0.3 сек
    char_pause = sample_rate // 2  # Пауза между символами
    word_pause = sample_rate  # Пауза между словами

    morse_code = []
    current_symbol = ""

    for dtype, duration in durations:
        if dtype == 'signal':
            if duration < dash_duration:
                current_symbol += '.'
            else:
                current_symbol += '-'
        elif dtype == 'pause':
            if duration > word_pause:
                morse_code.append(current_symbol)
                morse_code.append(' ')
                current_symbol = ""
            elif duration > char_pause:
                morse_code.append(current_symbol)
                current_symbol = ""

    if current_symbol:
        morse_code.append(current_symbol)

    return ''.join(morse_code)

def morse_to_text(morse_code):
    words = morse_code.split(' ')
    decoded_text = []
    
    for word in words:
        letters = word.split()
        decoded_word = ''.join(MORSE_CODE_DICT.get(letter, '') for letter in letters)
        decoded_text.append(decoded_word)

    return ' '.join(decoded_text)

# Пример использования
audio_file = "morse_signal.wav"  # Укажите путь к файлу
durations, sample_rate = process_audio(audio_file)
morse_code = decode_morse(durations, sample_rate)
decoded_message = morse_to_text(morse_code)

print("Декодированное сообщение:", decoded_message)
