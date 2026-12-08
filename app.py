import os

from flask import Flask, render_template, redirect, request, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app=Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)
users_done_task={}
users_undone_task={}
users_todo_list={}
users_message={}
message=""
password=[]
username=[]
user={}

@app.route("/")
def home():
    return render_template("to-do_login_page.html")

@app.route("/login_page", methods=["POST"])
def login_page():
    new_username=request.form.get("entered-username_","").strip()
    new_password=request.form.get("entered-password_", "")
    username_find= user.get(new_username)
    if new_username == "" or new_password == "":
        return render_template(
            "to-do_login_page.html",
            error="not typed password or username",
        )
    if username_find and check_password_hash(username_find, new_password):
        session["indv_username"]=new_username
        indv_username=new_username
        todo_list=users_todo_list[indv_username]
        done_task=users_done_task[indv_username]
        undone_task=users_undone_task[indv_username]
        message=users_message[indv_username]

        done_len=len(done_task)
        undone_len=len(undone_task)
        total=len(todo_list)
        if total == 0:
            done_percent=0
        else:
            done_percent = round(len(done_task) * 100 / total)
        undone_percent=100 - (done_percent)
        print(todo_list)
        return render_template(
                "to-do_home_page.html",
                tasks=todo_list,
                done_task=done_task,
                undone_task=undone_task,
                done_len=done_len,
                undone_len=undone_len,
                done_percent=done_percent,
                undone_percent=undone_percent,
                note=message
            )
    else:
        return render_template(
            "to-do_login_page.html",
            error="incorect username or password",
        )

@app.route("/create_new_pressed", methods=["POST"])
def create_new_pressed():
    return render_template(
        "to-do_signin_page.html"
    )

@app.route("/signin_page", methods=["POST"])
def signin_page():
    new_username=request.form.get("new_username_", "").strip()
    new_password=request.form.get("new_password_", "")
    new_password_x2=request.form.get("new_password_x2_")
    if new_password != new_password_x2:
        return render_template(
            "to-do_signin_page.html",
            error="both password much be same",
        )
    else:
        if len(new_password)<8:
            return render_template(
                "to-do_signin_page.html",
                error="password much be at lest 8 charecters long"
            )
        else:
            if new_username == "":
                return render_template(
                    "to-do_signin_page.html",
                    error="type in a username"
                )
            else:
                if new_username in user:
                    return render_template(
                        "to-do_signin_page.html",
                        error="this username is taken try a different one",
                    )
                else:
                    user[new_username]=generate_password_hash(new_password)
                    users_done_task[new_username]=[]
                    users_undone_task[new_username]=[]
                    users_todo_list[new_username]=[]
                    users_message[new_username]=""
                    session["indv_username"]= new_username
                    return redirect(url_for("home_page_"))

@app.route("/home_page", methods=["GET"])
def home_page_():

    indv_username = session.get("indv_username")
    if indv_username not in user:
        return render_template(
            "to-do_login_page.html"
        )
    done_task=users_done_task[indv_username]
    undone_task=users_undone_task[indv_username]
    todo_list=users_todo_list[indv_username]
    message=users_message[indv_username]

    total=len(todo_list)
    if total == 0:
        done_percent=0
    else:
        done_percent = round(len(done_task) * 100 / total)
    undone_percent=100-done_percent
    done_len=len(done_task)
    undone_len=len(undone_task)
    print(todo_list)
    return render_template(
        "to-do_home_page.html",
        tasks=todo_list,
        done_task=done_task,
        undone_task=undone_task,
        done_len=done_len,
        undone_len=undone_len,
        done_percent=done_percent,
        undone_percent=undone_percent,
        note=message,
    )

@app.route("/add", methods=["POST"])
def add():

    indv_username=session.get("indv_username")
    if indv_username not in user:
        return render_template(
            "to-do_login_page.html"
        )
    done_task=users_done_task[indv_username]
    undone_task=users_undone_task[indv_username]
    todo_list=users_todo_list[indv_username]
    message=users_message[indv_username]

    add_task=request.form.get("task","")
    if add_task != "" :
        todo_list.append(add_task)
        undone_task.append(add_task)
    total=len(todo_list)
    if total == 0:
        done_percent=0
    else:
        done_percent=round(len(done_task)*100/total)
    undone_percent=100-done_percent
    done_len=len(done_task)
    undone_len=len(undone_task)
    print(todo_list)
    return render_template(
        "to-do_home_page.html",
        tasks=todo_list,
        done_task=done_task,
        undone_task=undone_task,
        done_len=done_len,
        undone_len=undone_len,
        done_percent=done_percent,
        undone_percent=undone_percent,
        note=message,
    )

@app.route("/delete", methods=["POST"])
def delete():

    indv_username=session.get("indv_username")
    if indv_username not in user:
        return render_template(
            "to-do_login_page.html"
        )
    done_task=users_done_task[indv_username]
    undone_task=users_undone_task[indv_username]
    todo_list=users_todo_list[indv_username]
    message=users_message[indv_username]

    index=int(request.form.get("index",""))
    del_val=todo_list[index]
    todo_list.pop(index)
    if del_val in undone_task:
        undone_task.remove(del_val)
    if del_val in done_task:
        done_task.remove(del_val)
    total=len(todo_list)
    if total == 0:
        done_percent=0
    else:
        done_percent=round(len(done_task)*100/total)
    undone_percent=100-done_percent
    done_len=len(done_task)
    undone_len=len(undone_task)
    print(todo_list)
    return render_template(
        "to-do_home_page.html",
        tasks=todo_list,
        done_task=done_task,
        undone_task=undone_task,
        done_len=done_len,
        undone_len=undone_len,
        done_percent=done_percent,
        undone_percent=undone_percent,
        note=message,
    )

@app.route("/done", methods=["POST"])
def done():
    
    indv_username=session.get("indv_username")
    if indv_username not in user:
        return render_template(
            "to-do_login_page.html"
        )
    todo_list=users_todo_list[indv_username]
    done_task=users_done_task[indv_username]
    undone_task=users_undone_task[indv_username]
    message=users_message[indv_username]

    did_index=int(request.form.get("index",""))
    did_val=todo_list[did_index]
    if did_val in undone_task:
        undone_task.remove(did_val)
    if did_val not in done_task:
        done_task.append(did_val)
    total=len(todo_list)
    if total == 0:
        done_percent=0
    else:
        done_percent=round(len(done_task)*100/total)
    undone_percent=100-done_percent
    done_len=len(done_task)
    undone_len=len(undone_task)
    print(todo_list)
    return render_template(
        "to-do_home_page.html",
        tasks=todo_list,
        done_task=done_task,
        undone_task=undone_task,
        done_len=done_len,
        undone_len=undone_len,
        done_percent=done_percent,
        undone_percent=undone_percent,
        note=message,
    )

@app.route("/undone", methods=["POST"])
def undone():

    indv_username=session.get("indv_username")
    if indv_username not in user:
        return render_template(
            "to-do_login_page.html"
        )
    done_task=users_done_task[indv_username]
    undone_task=users_undone_task[indv_username]
    todo_list=users_todo_list[indv_username]
    message=users_message[indv_username]

    didnt_index=int(request.form.get("index",""))
    didnt_val=todo_list[didnt_index]
    if didnt_val in done_task:
        done_task.remove(didnt_val)
    if didnt_val not in undone_task:
        undone_task.append(didnt_val)
    total=len(todo_list)
    if total == 0:
        done_percent=0
    else:
        done_percent=round(len(done_task)*100/total)
    undone_percent=100-done_percent
    done_len=len(done_task)
    undone_len=len(undone_task)
    print(todo_list)
    return render_template(
        "to-do_home_page.html",
        tasks=todo_list,
        done_task=done_task,
        undone_task=undone_task,
        done_len=done_len,
        undone_len=undone_len,
        done_percent=done_percent,
        undone_percent=undone_percent,
        note=message
    )
@app.route("/logout", methods=["POST"])
def logout():
    indv_username=session.get("indv_username")
    if indv_username is None:
        return render_template(
            "to-do_login_page.html"
        )
    else:
        session.pop("indv_username")
        return render_template(
            "to-do_login_page.html",
        )

@app.route("/note", methods=["GET", "POST"])
def note():
    indv_username=session.get("indv_username")
    if indv_username not in user:
        return render_template(
            "to-do_login_page.html"
        )
    done_task=users_done_task[indv_username]
    undone_task=users_undone_task[indv_username]
    todo_list=users_todo_list[indv_username]

    message=users_message[indv_username]

    if request.method == "POST":
        message=request.form.get("message", "")
        users_message[indv_username]=message
    total=len(todo_list)
    done_len=len(done_task)
    undone_len=len(undone_task)
    if total == 0:
        done_percent=0
    else:
        done_percent = round(len(done_task) * 100 / total)
    undone_percent=100-done_percent
    print(todo_list)
    return render_template(
        "to-do_home_page.html",
        done_task=done_task,
        undone_task=undone_task,
        tasks=todo_list,
        done_len=done_len,
        undone_len=undone_len,
        done_percent=done_percent,
        undone_percent=undone_percent,
        note=message,
    )

if __name__ == "__main__":
    app.run(debug=True)
