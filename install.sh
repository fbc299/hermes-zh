#!/bin/bash
# Hermes Agent 中文汉化安装脚本
# 用法: bash install.sh [--venv /path/to/venv] [--local]
# 默认: 同时覆盖 venv 和 ~/.local 两处路径

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
FILES_DIR="$SCRIPT_DIR/files"

# 默认路径
VENV_SITE=""
LOCAL_SITE="$HOME/.local/lib/python3.11/site-packages"

# 参数解析
USE_VENV=true
USE_LOCAL=true

while [[ $# -gt 0 ]]; do
    case "$1" in
        --venv)
            VENV_SITE="$2/site-packages"
            shift 2
            ;;
        --venv-only)
            USE_LOCAL=false
            shift
            ;;
        --local-only)
            USE_VENV=false
            shift
            ;;
        --help|-h)
            echo "Hermes Agent 中文汉化安装脚本"
            echo ""
            echo "用法: bash install.sh [选项]"
            echo ""
            echo "选项:"
            echo "  --venv /path/to/venv   指定 venv 路径 (默认: 自动检测)"
            echo "  --venv-only            仅汉化 venv 路径"
            echo "  --local-only           仅汉化 ~/.local 路径"
            echo "  --help                 显示帮助"
            echo ""
            echo "汉化文件:"
            echo "  - hermes_cli/commands.py   CLI 命令描述、@-参考、帮助文本"
            echo "  - gateway/run.py           网关消息、限流提示、平台消息、日志"
            echo "  - run_agent.py             代理错误消息、模型兼容提示"
            exit 0
            ;;
        *)
            echo "未知参数: $1 (使用 --help 查看帮助)"
            exit 1
            ;;
    esac
done

# 自动检测 venv 路径
if [ -z "$VENV_SITE" ]; then
    # 尝试常见路径
    for candidate in \
        "$HOME/hermes-venv/lib/python3.11/site-packages" \
        "$HOME/.hermes/venv/lib/python3.11/site-packages" \
        "/vol1/fbc299/hermes-venv/lib/python3.11/site-packages" \
        "$(dirname $(which hermes 2>/dev/null) 2>/dev/null)/../lib/python3.11/site-packages"; do
        if [ -d "$candidate/hermes_cli" ]; then
            VENV_SITE="$candidate"
            break
        fi
    done
fi

# 验证文件存在
for f in commands.py run.py run_agent.py; do
    if [ ! -f "$FILES_DIR/$f" ]; then
        echo "❌ 缺少汉化文件: $FILES_DIR/$f"
        echo "请确保在 hermes-zh 项目根目录运行此脚本"
        exit 1
    fi
done

echo "🔧 Hermes Agent 中文汉化安装 v0.15.1"
echo "========================================"

# 备份函数
backup_file() {
    local target="$1"
    if [ -f "$target" ]; then
        local backup="${target}.bak.$(date +%Y%m%d%H%M%S)"
        cp "$target" "$backup"
        echo "  📦 备份: $(basename $target) → $(basename $backup)"
    fi
}

# 安装函数
install_to() {
    local site_dir="$1"
    local label="$2"
    
    if [ ! -d "$site_dir/hermes_cli" ]; then
        echo "⚠️  跳过 $label: 未找到 hermes_cli 目录 ($site_dir)"
        return
    fi
    
    echo ""
    echo "📂 安装到: $label"
    echo "   路径: $site_dir"
    
    # 备份原文件
    backup_file "$site_dir/hermes_cli/commands.py"
    backup_file "$site_dir/gateway/run.py"
    backup_file "$site_dir/run_agent.py"
    
    # 复制汉化文件
    cp "$FILES_DIR/commands.py" "$site_dir/hermes_cli/commands.py"
    cp "$FILES_DIR/run.py" "$site_dir/gateway/run.py"
    cp "$FILES_DIR/run_agent.py" "$site_dir/run_agent.py"
    
    echo "  ✅ hermes_cli/commands.py"
    echo "  ✅ gateway/run.py"
    echo "  ✅ run_agent.py"
}

# 执行安装
if [ "$USE_VENV" = true ] && [ -n "$VENV_SITE" ]; then
    install_to "$VENV_SITE" "venv"
fi

if [ "$USE_LOCAL" = true ]; then
    install_to "$LOCAL_SITE" "~/.local"
fi

# 语法检查
echo ""
echo "🔍 语法检查..."
errors=0
for target_site in ${VENV_SITE:+"$VENV_SITE"} "$LOCAL_SITE"; do
    [ -d "$target_site/hermes_cli" ] || continue
    for f in hermes_cli/commands.py gateway/run.py run_agent.py; do
        if ! python3 -c "import py_compile; py_compile.compile('$target_site/$f', doraise=True)" 2>/dev/null; then
            echo "  ❌ $target_site/$f 语法错误!"
            errors=$((errors + 1))
        fi
    done
done

if [ $errors -gt 0 ]; then
    echo ""
    echo "❌ $errors 个文件语法检查失败，请检查上方错误信息"
    exit 1
fi

echo "  ✅ 全部通过"
echo ""
echo "🎉 汉化安装完成！"
echo ""
echo "💡 提示:"
echo "   - 运行 hermes update 后需重新执行此脚本"
echo "   - 原文件已备份为 .bak.YYYYMMDDHHMMSS 格式"
echo "   - 如需恢复: 将 .bak 文件重命名回原文件名即可"
