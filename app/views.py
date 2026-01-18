import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from .models import insert_api_key, list_api_keys

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    return redirect(url_for('main.submit_page'))


@bp.route('/submit', methods=['GET'])
def submit_page():
    return render_template('submit.html')


@bp.route('/submit', methods=['POST'])
def submit_api_key():
    api_key = request.form.get('api_key', '').strip()
    nickname = request.form.get('nickname', '').strip() or None
    note = request.form.get('note', '').strip() or None

    if not api_key:
        flash('API Key 不能为空', 'error')
        return redirect(url_for('main.submit_page'))

    db_path = current_app.config['DATABASE']
    try:
        insert_api_key(db_path, api_key, nickname, note)
        flash('提交成功，感谢您的支持！', 'success')
    except Exception as e:
        current_app.logger.exception('保存 API Key 失败')
        flash('保存失败，请稍后再试', 'error')

    return redirect(url_for('main.submit_page'))


@bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'GET':
        return render_template('admin_login.html')
    password = request.form.get('password', '')
    if password == current_app.config.get('ADMIN_PASSWORD'):
        session['admin'] = True
        return redirect(url_for('main.admin_list'))
    flash('登录失败', 'error')
    return redirect(url_for('main.admin_login'))


@bp.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('main.admin_login'))


@bp.route('/admin/list')
def admin_list():
    if not session.get('admin'):
        return redirect(url_for('main.admin_login'))
    db_path = current_app.config['DATABASE']
    rows = list_api_keys(db_path)
    return render_template('admin_list.html', rows=rows)

