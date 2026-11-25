section .data
    msg db "Hello world!", 0xA
    msg_len equ $ - msg

section .bss
    user_input resb 20                ; reserve 20 bytes

section .text
    global _start
    global _print
    global _input
    global _print_user_input
    global _exit
    global _print_universal

_start:
    CALL _print
    CALL _input
    CALL _exit

_print:
    mov rax, 4                         ; sys_write call
    mov rbx, 1                         ; stdout
    mov rcx, msg                       ; text
    mov rdx, msg_len                   ; délka textu
    int 0x80                           ; call kernel

_input:
    mov rax, 3
    mov rbx, 0
    mov rcx, user_input
    mov rdx, 20
    int 0x80

_print_user_input:
    mov rax, 4
    mov rbx, 1
    mov rcx, user_input
    mov rdx, 20
    int 0x80

_exit:
    mov rax, 1                         ; sys call for exit
    xor rbx, rbx                       ; exit code 0
    int 0x80

_print_universal:
    push rbp
    mov rbp, rsp