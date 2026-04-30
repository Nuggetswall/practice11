import pygame
import math # Импортируем math для точного расчета точек равностороннего треугольника

def main():
    pygame.init()
    # Увеличим окно, чтобы все помещалось и было удобно рисовать
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Моя Рисовалка (Расширенная версия)")
    clock = pygame.time.Clock()
    
    # --- НАСТРОЙКА ШРИФТА ---
    pygame.font.init()
    font = pygame.font.SysFont("arial", 18) 
    
    # --- СОЗДАЕМ ХОЛСТ ДЛЯ РИСОВАНИЯ ---
    canvas = pygame.Surface((800, 600))
    canvas.fill((255, 255, 255)) 
    
    radius = 15
    color = (0, 0, 255)       
    brush_shape = 'circle'    
    last_pos = None           
    show_help = True          
    
    # Обновленный список инструкций с новыми фигурами
    instructions = [
        "H - Скрыть/Показать эту подсказку",
        "ЛКМ (удерживать) - Рисовать",
        "Стрелки Вверх/Вниз - Изменить размер кисти",
        "C / Q - Круглая / Квадратная кисть",
        "1 - Квадрат (отдельная фигура)",
        "2 - Прямоугольный треугольник",
        "3 - Равносторонний треугольник",
        "4 - Ромб",
        "R / G / B - Красный / Зеленый / Синий цвет",
        "E - Ластик",
        "Пробел - Очистить весь холст"
    ]
    
    while True:
        pressed = pygame.key.get_pressed()
        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and ctrl_held:
                    return
                if event.key == pygame.K_F4 and alt_held:
                    return
                if event.key == pygame.K_ESCAPE:
                    return
                
                # --- УПРАВЛЕНИЕ ИНСТРУКЦИЕЙ И ХОЛСТОМ ---
                if event.key == pygame.K_h:
                    show_help = not show_help
                if event.key == pygame.K_SPACE:
                    canvas.fill((255, 255, 255))
                
                # --- ВЫБОР ЦВЕТА И ЛАСТИК ---
                if event.key == pygame.K_r:
                    color = (255, 0, 0)       
                elif event.key == pygame.K_g:
                    color = (0, 255, 0)       
                elif event.key == pygame.K_b:
                    color = (0, 0, 255)       
                elif event.key == pygame.K_e:
                    color = (255, 255, 255)   
                
                # --- ВЫБОР ФОРМЫ КИСТИ И НОВЫХ ФИГУР ---
                elif event.key == pygame.K_c:
                    brush_shape = 'circle'    
                elif event.key == pygame.K_q:
                    brush_shape = 'rect'      
                elif event.key == pygame.K_1:
                    brush_shape = 'square'           # Квадрат
                elif event.key == pygame.K_2:
                    brush_shape = 'right_triangle'   # Прямоугольный треугольник
                elif event.key == pygame.K_3:
                    brush_shape = 'eq_triangle'      # Равносторонний треугольник
                elif event.key == pygame.K_4:
                    brush_shape = 'rhombus'          # Ромб
                
                # --- ИЗМЕНЕНИЕ ТОЛЩИНЫ КИСТИ ---
                elif event.key == pygame.K_UP:
                    radius = min(200, radius + 5) 
                elif event.key == pygame.K_DOWN:
                    radius = max(1, radius - 5)   
            
            # --- ЛОГИКА РИСОВАНИЯ ---
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: 
                    drawLineBetween(canvas, event.pos, event.pos, radius, color, brush_shape)
                    last_pos = event.pos
            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    last_pos = None
            
            if event.type == pygame.MOUSEMOTION:
                if pygame.mouse.get_pressed()[0]: 
                    current_pos = event.pos
                    if last_pos is None:
                        last_pos = current_pos
                    
                    drawLineBetween(canvas, last_pos, current_pos, radius, color, brush_shape)
                    last_pos = current_pos

        # --- ОТРИСОВКА НА ЭКРАН ---
        screen.blit(canvas, (0, 0))
        
        if show_help:
            y_offset = 10 
            for line in instructions:
                text_surface = font.render(line, True, (50, 50, 50)) 
                screen.blit(text_surface, (10, y_offset))
                y_offset += 25 
                
        pygame.display.flip()
        clock.tick(60)

def drawLineBetween(surface, start, end, width, color, brush_shape):
    dx = start[0] - end[0]
    dy = start[1] - end[1]
    iterations = max(abs(dx), abs(dy))
    
    if iterations == 0:
        iterations = 1
        
    for i in range(iterations):
        progress = 1.0 * i / iterations
        aprogress = 1 - progress
        
        x = int(aprogress * start[0] + progress * end[0])
        y = int(aprogress * start[1] + progress * end[1])
        
        # --- ОТРИСОВКА ВЫБРАННОЙ ФИГУРЫ ---
        
        if brush_shape == 'circle':
            pygame.draw.circle(surface, color, (x, y), width)
            
        elif brush_shape == 'rect' or brush_shape == 'square':
            # Квадрат: рисуем прямоугольник с равными сторонами.
            # Координаты левого верхнего угла смещаются на -width, чтобы курсор был ровно в центре
            rect = pygame.Rect(x - width, y - width, width * 2, width * 2)
            pygame.draw.rect(surface, color, rect)
            
        elif brush_shape == 'right_triangle':
            # Прямоугольный треугольник (прямой угол расположен слева-снизу)
            # Точка 1: Левый верхний угол
            # Точка 2: Левый нижний угол (прямой угол)
            # Точка 3: Правый нижний угол
            points = [
                (x - width, y - width), 
                (x - width, y + width), 
                (x + width, y + width)
            ]
            pygame.draw.polygon(surface, color, points)
            
        elif brush_shape == 'eq_triangle':
            # Равносторонний треугольник
            # Используем тригонометрию для вычисления точек, вписанных в окружность заданного радиуса (width).
            # cos(30°) ≈ 0.866, sin(30°) = 0.5
            x_offset = int(width * 0.866)
            y_offset = int(width * 0.5)
            
            # Точка 1: Вершина строго сверху
            # Точка 2: Нижняя левая вершина
            # Точка 3: Нижняя правая вершина
            points = [
                (x, y - width),
                (x - x_offset, y + y_offset),
                (x + x_offset, y + y_offset)
            ]
            pygame.draw.polygon(surface, color, points)
            
        elif brush_shape == 'rhombus':
            # Ромб (или алмаз)
            # Координаты строятся от центра (x, y) по осям вверх/вниз и влево/вправо
            points = [
                (x, y - width), # Верхняя точка
                (x + width, y), # Правая точка
                (x, y + width), # Нижняя точка
                (x - width, y)  # Левая точка
            ]
            pygame.draw.polygon(surface, color, points)

# Запуск программы
if __name__ == "__main__":
    main()