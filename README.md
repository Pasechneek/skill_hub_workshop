
# Установка
Наиболее простой вариант установить llama в Linux - через пакетный менеджер.
```bash
sudo snap install llama
```

```bash
sudo apt install llama.cpp-tools
```
Итог, llama работает (возможно, не самая свежая версия) но использует CPU

# Запуск LLM сервера

## Сборка llama
Сборка llama под использование GPU и CUDA оправдалась - задачи стали выполняться в разы быстрее. 
```bash
cmake -B build -DGGML_CUDA=ON -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc
cmake --build build --config Release -j
```

------------------------------------------------------------------------------------

## Запуск llama сервера 

### Вариант 1
```bash
./llama-server -m /home/danil/Programming/llm/llama.cpp/models/Qwen2.5-7B-Instruct-Q4_K_M.gguf --host 0.0.0.0 --port 8080 -ngl 99 -c 5000 
```



### Вариант 2

```bash
./llama-server -m /home/danil/Programming/llm/llama.cpp/models/Qwen4-HOPE-P62.5-4.0BPW.gguf --ple /home/danil/Programming/llm/llama.cpp/models/Qwen4-35B-A3B-engram-Q8_0.gguf_file -ngl 99 --cpu-moe --moe-cache-mib 512 --host 0.0.0.0 --port 8080 -c 4096

--lazy-mode on


--moe-cache-mib 2304 --moe-cache-cpu-share 0.5 -c 24576 -b 128 -ub 128 -np 1 --load-mode mmap 
```
Итог: не хватило мощностей... Особенно RAM. + Возникли проблемы с драйверами... 



### Вариант 3

```bash
./llama-server -m /home/danil/Programming/llm/llama.cpp/models/qwen2.5-coder-14b-instruct-q4_k_m.gguf -ngl 22 --host 0.0.0.0 --port 8080 -c 5000 

-n 4000
```
Итог: Модель работает, но не способна изменять файлы.




### Вариант 4

```bash
./llama-server -m /home/danil/Programming/llm/llama.cpp/models/Qwen3-14B-sk-it.Q4_K_M.gguf -ngl 16 --host 0.0.0.0 --port 8080 -c 4096 --grammar-file ru_en.gbnf  
```
Итог: модель способна менять файлы, но работает на словацком языке



### Вариант 4
ggml-vocab-deepseek-coder.gguf

./llama-server -m /home/danil/Programming/llm/llama.cpp/models/ggml-vocab-deepseek-coder.gguf --host 0.0.0.0 --port 8080 -ngl 99 -c 5000 


## Ключи
--gpu-layers 1    (видимо устаревший ключ, т.к. можно использовать ngl. Параметр устанавливается от 0 до 99 )
--grammar-file ru_en.gbnf    
--grammar 'root ::= char+ "\n" char ::= [а-яА-Яa-zA-Z0-9 ]+ "\n"'


# Мои модели

qwen2.5-coder-14b-instruct-q4_k_m.gguf 


Qwen4-HOPE-P62.5-4.0BPW.gguf - 24 млрд. --- не хватает выч. мощностей. 


Qwen2.5-7B-Instruct-Q4_K_M.gguf   - 7 миллиардов параметров. Работает, на процессоре - медленно, на GPU - быстрее. При работе с файлами допускает ошибки.  



-rw-rw-r-- 1 danil danil  4825676 Dec  8 23:41 ggml-vocab-aquila.gguf
-rw-rw-r-- 1 danil danil  1340998 Dec  8 23:41 ggml-vocab-baichuan.gguf
-rw-rw-r-- 1 danil danil   627549 Dec  8 23:41 ggml-vocab-bert-bge.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-bert-bge.gguf.inp
-rw-rw-r-- 1 danil danil     1636 Dec  8 23:41 ggml-vocab-bert-bge.gguf.out
-rw-rw-r-- 1 danil danil 10874545 Dec  8 23:41 ggml-vocab-command-r.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-command-r.gguf.inp
-rw-rw-r-- 1 danil danil     1905 Dec  8 23:41 ggml-vocab-command-r.gguf.out
-rw-rw-r-- 1 danil danil  1156067 Dec  8 23:41 ggml-vocab-deepseek-coder.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-deepseek-coder.gguf.inp
-rw-rw-r-- 1 danil danil     2096 Dec  8 23:41 ggml-vocab-deepseek-coder.gguf.out
-rw-rw-r-- 1 danil danil  3970167 Dec  8 23:41 ggml-vocab-deepseek-llm.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-deepseek-llm.gguf.inp
-rw-rw-r-- 1 danil danil     1920 Dec  8 23:41 ggml-vocab-deepseek-llm.gguf.out
-rw-rw-r-- 1 danil danil  2287728 Dec  8 23:41 ggml-vocab-falcon.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-falcon.gguf.inp
-rw-rw-r-- 1 danil danil     2002 Dec  8 23:41 ggml-vocab-falcon.gguf.out
-rw-rw-r-- 1 danil danil 15776467 Dec  8 23:41 ggml-vocab-gemma-4.gguf
-rw-rw-r-- 1 danil danil     1922 Dec  8 23:41 ggml-vocab-gemma-4.gguf.inp
-rw-rw-r-- 1 danil danil     2185 Dec  8 23:41 ggml-vocab-gemma-4.gguf.out
-rw-rw-r-- 1 danil danil  1766807 Dec  8 23:41 ggml-vocab-gpt-2.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-gpt-2.gguf.inp
-rw-rw-r-- 1 danil danil     2147 Dec  8 23:41 ggml-vocab-gpt-2.gguf.out
-rw-rw-r-- 1 danil danil  1771431 Dec  8 23:41 ggml-vocab-gpt-neox.gguf
-rw-rw-r-- 1 danil danil  7818140 Dec  8 23:41 ggml-vocab-llama-bpe.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-llama-bpe.gguf.inp
-rw-rw-r-- 1 danil danil     1739 Dec  8 23:41 ggml-vocab-llama-bpe.gguf.out
-rw-rw-r-- 1 danil danil   723869 Dec  8 23:41 ggml-vocab-llama-spm.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-llama-spm.gguf.inp
-rw-rw-r-- 1 danil danil     2685 Dec  8 23:41 ggml-vocab-llama-spm.gguf.out
-rw-rw-r-- 1 danil danil  1771393 Dec  8 23:41 ggml-vocab-mpt.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-mpt.gguf.inp
-rw-rw-r-- 1 danil danil     1895 Dec  8 23:41 ggml-vocab-mpt.gguf.out
-rw-rw-r-- 1 danil danil  6821877 Dec  8 23:41 ggml-vocab-nomic-bert-moe.gguf
-rw-rw-r-- 1 danil danil   726019 Dec  8 23:41 ggml-vocab-phi-3.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-phi-3.gguf.inp
-rw-rw-r-- 1 danil danil     2685 Dec  8 23:41 ggml-vocab-phi-3.gguf.out
-rw-rw-r-- 1 danil danil  5928681 Dec  8 23:41 ggml-vocab-qwen2.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-qwen2.gguf.inp
-rw-rw-r-- 1 danil danil     1765 Dec  8 23:41 ggml-vocab-qwen2.gguf.out
-rw-rw-r-- 1 danil danil  5928682 Dec  8 23:41 ggml-vocab-qwen35.gguf
-rw-rw-r-- 1 danil danil     2651 Dec  8 23:41 ggml-vocab-qwen35.gguf.inp
-rw-rw-r-- 1 danil danil     3570 Dec  8 23:41 ggml-vocab-qwen35.gguf.out
-rw-rw-r-- 1 danil danil  1720710 Dec  8 23:41 ggml-vocab-refact.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-refact.gguf.inp
-rw-rw-r-- 1 danil danil     1918 Dec  8 23:41 ggml-vocab-refact.gguf.out
-rw-rw-r-- 1 danil danil  1719346 Dec  8 23:41 ggml-vocab-starcoder.gguf
-rw-rw-r-- 1 danil danil     1943 Dec  8 23:41 ggml-vocab-starcoder.gguf.inp
-rw-rw-r-- 1 danil danil     1920 Dec  8 23:41 ggml-vocab-starcoder.gguf.out




# Запуск llm-агента 

```bash
source .venv/bin/activate
```


```bash
uv run python3 src/skill_hub_1/4.py

```


# Проверить результат
```bash
python3 src/skill_hub_1/currate.py
```



# Вопросы 
1. Нужно ли компилировать llama.cpp под конкретную модель? 
2. Где лучше хранить модели? 
3. Что означают маркировки у файлов, как их отличать? 


# Выводы 