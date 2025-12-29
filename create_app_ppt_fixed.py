from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR

def create_app_development_ppt():
    # 创建一个新的演示文稿
    prs = Presentation()
    
    # 设置幻灯片大小为宽屏 (16:9)
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    # 1. 封面页
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # 空白版式
    
    # 设置背景色
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(26, 35, 126)  # 深蓝色背景
    
    # 添加标题
    title_box = slide.shapes.add_textbox(Inches(2), Inches(2), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "APP开发全流程"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)  # 白色
    p.alignment = PP_ALIGN.CENTER
    
    # 添加副标题
    subtitle_box = slide.shapes.add_textbox(Inches(2), Inches(3.8), Inches(9), Inches(0.8))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.clear()
    p2 = subtitle_frame.paragraphs[0]
    p2.text = "从概念到上线的完整指南"
    p2.font.size = Pt(24)
    p2.font.color.rgb = RGBColor(173, 216, 230)  # 浅蓝色
    p2.alignment = PP_ALIGN.CENTER
    
    # 添加公司/作者信息
    author_box = slide.shapes.add_textbox(Inches(2), Inches(5.5), Inches(9), Inches(0.5))
    author_frame = author_box.text_frame
    author_frame.clear()
    p3 = author_frame.paragraphs[0]
    p3.text = "Qoder智能助手 | 2025"
    p3.font.size = Pt(16)
    p3.font.color.rgb = RGBColor(200, 200, 200)
    p3.alignment = PP_ALIGN.CENTER
    
    # 2. 目录页
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(248, 248, 255)  # 轻微蓝色背景
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "目录 Contents"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 目录内容
    content_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(11), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    # 添加目录项
    items = [
        "1. 项目规划与需求分析",
        "2. 市场调研与竞品分析", 
        "3. 产品设计与原型制作",
        "4. UI/UX设计",
        "5. 技术架构与开发",
        "6. 测试与优化",
        "7. 发布与运营",
        "8. 总结与展望"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(12)
    
    # 3. 项目规划与需求分析
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "1. 项目规划与需求分析"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "明确项目目标",
        "确定目标用户群体", 
        "功能需求梳理",
        "技术可行性评估",
        "时间与资源规划",
        "风险评估与应对策略"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(33, 150, 243)  # 蓝色
    shape.line.color.rgb = RGBColor(33, 150, 243)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "需求确认"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(255, 152, 0)  # 橙色装饰条
    
    # 4. 市场调研与竞品分析
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(248, 248, 255)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "2. 市场调研与竞品分析"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "目标市场分析",
        "用户需求调研", 
        "竞争对手研究",
        "功能差异化分析",
        "定价策略研究",
        "推广渠道分析"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(255, 152, 0)  # 橙色
    shape.line.color.rgb = RGBColor(255, 152, 0)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "竞品分析"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(33, 150, 243)  # 蓝色装饰条
    
    # 5. 产品设计与原型制作
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "3. 产品设计与原型制作"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "功能架构设计",
        "信息架构梳理", 
        "交互流程设计",
        "原型图制作",
        "用户流程优化",
        "原型测试与迭代"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0, 150, 136)  # 青色
    shape.line.color.rgb = RGBColor(0, 150, 136)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "原型设计"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(255, 87, 34)  # 深橙色装饰条
    
    # 6. UI/UX设计
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(245, 245, 245)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "4. UI/UX设计"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "视觉风格设计",
        "界面布局规划", 
        "交互细节设计",
        "用户体验优化",
        "设计规范制定",
        "设计资源交付"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(76, 175, 80)  # 绿色
    shape.line.color.rgb = RGBColor(76, 175, 80)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "UI/UX设计"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(156, 39, 176)  # 紫色装饰条
    
    # 7. 技术架构与开发
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "5. 技术架构与开发"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "技术选型决策",
        "系统架构设计", 
        "数据库设计",
        "API接口设计",
        "前后端开发",
        "版本控制管理"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(233, 30, 99)  # 粉色
    shape.line.color.rgb = RGBColor(233, 30, 99)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "技术开发"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(255, 193, 7)  # 琥珀色装饰条
    
    # 8. 测试与优化
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(248, 248, 255)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "6. 测试与优化"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "功能测试",
        "性能测试", 
        "兼容性测试",
        "用户体验测试",
        "Bug修复",
        "性能优化"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(156, 39, 176)  # 紫色
    shape.line.color.rgb = RGBColor(156, 39, 176)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "测试优化"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(76, 175, 80)  # 绿色装饰条
    
    # 9. 发布与运营
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "7. 发布与运营"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(26, 35, 126)
    p.alignment = PP_ALIGN.LEFT
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(6), Inches(5))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "应用商店发布",
        "推广策略制定", 
        "用户反馈收集",
        "数据分析",
        "版本迭代",
        "用户维护"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.left_indent = Inches(0.3)
        p.space_after = Pt(10)
    
    # 添加图标
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8), Inches(2), Inches(4), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(255, 87, 34)  # 深橙色
    shape.line.color.rgb = RGBColor(255, 87, 34)
    
    textbox = shape.text_frame
    textbox.clear()
    p = textbox.paragraphs[0]
    p.text = "发布运营"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    p.font.bold = True
    
    # 添加装饰线条
    left = Inches(8)
    top = Inches(4)
    width = Inches(4)
    height = Inches(0.2)
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0, 150, 136)  # 青色装饰条
    
    # 10. 总结与展望
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 背景
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(26, 35, 126)
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(12), Inches(1))
    title_frame = title_box.text_frame
    title_frame.clear()
    p = title_frame.paragraphs[0]
    p.text = "总结与展望"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    
    # 内容
    content_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(3))
    content_frame = content_box.text_frame
    content_frame.clear()
    
    items = [
        "APP开发是一个系统性工程，需要多部门协作",
        "每个阶段都至关重要，不可忽视任何环节", 
        "持续优化和迭代是APP成功的关键",
        "用户体验始终是开发的核心目标",
        "数据驱动决策，不断改进产品"
    ]
    
    for i, item in enumerate(items):
        if i == 0:
            p = content_frame.paragraphs[0]
        else:
            p = content_frame.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.left_indent = Inches(0.5)
        p.space_after = Pt(12)
    
    # 结尾
    end_box = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(11), Inches(0.8))
    end_frame = end_box.text_frame
    end_frame.clear()
    p = end_frame.paragraphs[0]
    p.text = "谢谢观看！"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 215, 0)
    p.alignment = PP_ALIGN.CENTER
    
    # 保存PPT
    prs.save('APP开发流程.pptx')
    print("PPT创建成功！文件已保存为 'APP开发流程.pptx'")

if __name__ == "__main__":
    create_app_development_ppt()