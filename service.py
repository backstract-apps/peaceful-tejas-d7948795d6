from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_analysis_jobs(request: Request, db: Session):

    query = db.query(models.AnalysisJobs)

    analysis_jobs_all = query.all()
    analysis_jobs_all = (
        [new_data.to_dict() for new_data in analysis_jobs_all]
        if analysis_jobs_all
        else analysis_jobs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_jobs_all": analysis_jobs_all},
    }
    return res


async def get_analysis_jobs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AnalysisJobs)
    query = query.filter(and_(models.AnalysisJobs.id == id))

    analysis_jobs_one = query.first()

    analysis_jobs_one = (
        (
            analysis_jobs_one.to_dict()
            if hasattr(analysis_jobs_one, "to_dict")
            else vars(analysis_jobs_one)
        )
        if analysis_jobs_one
        else analysis_jobs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_jobs_one": analysis_jobs_one},
    }
    return res


async def post_analysis_jobs(
    request: Request,
    db: Session,
    raw_data: schemas.PostAnalysisJobs,
):
    user_id: Union[int, float] = raw_data.user_id
    input_type: str = raw_data.input_type
    input_value: str = raw_data.input_value
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "input_type": input_type,
        "input_value": input_value,
        "created_at_dt": created_at_dt,
    }
    new_analysis_jobs = models.AnalysisJobs(**record_to_be_added)
    db.add(new_analysis_jobs)
    db.commit()
    db.refresh(new_analysis_jobs)
    analysis_jobs_inserted_record = new_analysis_jobs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_jobs_inserted_record": analysis_jobs_inserted_record},
    }
    return res


async def put_analysis_jobs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAnalysisJobsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    input_type: str = raw_data.input_type
    input_value: str = raw_data.input_value
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AnalysisJobs)
    query = query.filter(and_(models.AnalysisJobs.id == id))
    analysis_jobs_edited_record = query.first()

    if analysis_jobs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "input_type": input_type,
            "input_value": input_value,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(analysis_jobs_edited_record, key, value)

        db.commit()

        db.refresh(analysis_jobs_edited_record)

        analysis_jobs_edited_record = (
            analysis_jobs_edited_record.to_dict()
            if hasattr(analysis_jobs_edited_record, "to_dict")
            else vars(analysis_jobs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_jobs_edited_record": analysis_jobs_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_keyword_nodes(request: Request, db: Session):

    query = db.query(models.KeywordNodes)

    keyword_nodes_all = query.all()
    keyword_nodes_all = (
        [new_data.to_dict() for new_data in keyword_nodes_all]
        if keyword_nodes_all
        else keyword_nodes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"keyword_nodes_all": keyword_nodes_all},
    }
    return res


async def get_keyword_nodes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.KeywordNodes)
    query = query.filter(and_(models.KeywordNodes.id == id))

    keyword_nodes_one = query.first()

    keyword_nodes_one = (
        (
            keyword_nodes_one.to_dict()
            if hasattr(keyword_nodes_one, "to_dict")
            else vars(keyword_nodes_one)
        )
        if keyword_nodes_one
        else keyword_nodes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"keyword_nodes_one": keyword_nodes_one},
    }
    return res


async def post_keyword_nodes(
    request: Request,
    db: Session,
    raw_data: schemas.PostKeywordNodes,
):
    job_id: Union[int, float] = raw_data.job_id
    keyword_text: str = raw_data.keyword_text
    branch_type: str = raw_data.branch_type
    intent: str = raw_data.intent

    record_to_be_added = {
        "intent": intent,
        "job_id": job_id,
        "branch_type": branch_type,
        "keyword_text": keyword_text,
    }
    new_keyword_nodes = models.KeywordNodes(**record_to_be_added)
    db.add(new_keyword_nodes)
    db.commit()
    db.refresh(new_keyword_nodes)
    keyword_nodes_inserted_record = new_keyword_nodes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"keyword_nodes_inserted_record": keyword_nodes_inserted_record},
    }
    return res


async def put_keyword_nodes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutKeywordNodesId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    keyword_text: str = raw_data.keyword_text
    branch_type: str = raw_data.branch_type
    intent: str = raw_data.intent

    query = db.query(models.KeywordNodes)
    query = query.filter(and_(models.KeywordNodes.id == id))
    keyword_nodes_edited_record = query.first()

    if keyword_nodes_edited_record:
        for key, value in {
            "id": id,
            "intent": intent,
            "job_id": job_id,
            "branch_type": branch_type,
            "keyword_text": keyword_text,
        }.items():
            setattr(keyword_nodes_edited_record, key, value)

        db.commit()

        db.refresh(keyword_nodes_edited_record)

        keyword_nodes_edited_record = (
            keyword_nodes_edited_record.to_dict()
            if hasattr(keyword_nodes_edited_record, "to_dict")
            else vars(keyword_nodes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"keyword_nodes_edited_record": keyword_nodes_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJheXVzaHNvdGkwM0BnbWFpbC5jb20iLCAidXNlcl9pZCI6ICIxYjA3MmQ1ZjFkMGY0YWNhYWNmNmIxOWMxMGEyYWQwMSIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJBeXVzaFNvdGkiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzY0Njc4MDEsICJleHBpcnlfdGltZSI6IDE3NzY0Njc4MDF9x1qTI9t3QywpuOU7Qsy0KoPImlSxDr8IProPg4Y2QtvxaYHvHKGT7c0zCMyRZKFznp0vqEZk4yZk7VGN6q33DA",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_026ac890cfb44feebaeea7b93b0b4cbb",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def delete_analysis_jobs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AnalysisJobs)
    query = query.filter(and_(models.AnalysisJobs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analysis_jobs_deleted = record_to_delete.to_dict()
    else:
        analysis_jobs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analysis_jobs_deleted": analysis_jobs_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def delete_keyword_nodes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.KeywordNodes)
    query = query.filter(and_(models.KeywordNodes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        keyword_nodes_deleted = record_to_delete.to_dict()
    else:
        keyword_nodes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"keyword_nodes_deleted": keyword_nodes_deleted},
    }
    return res


async def get_business_profiles(request: Request, db: Session):

    query = db.query(models.BusinessProfiles)

    business_profiles_all = query.all()
    business_profiles_all = (
        [new_data.to_dict() for new_data in business_profiles_all]
        if business_profiles_all
        else business_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"business_profiles_all": business_profiles_all},
    }
    return res


async def get_business_profiles_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.BusinessProfiles)
    query = query.filter(and_(models.BusinessProfiles.id == id))

    business_profiles_one = query.first()

    business_profiles_one = (
        (
            business_profiles_one.to_dict()
            if hasattr(business_profiles_one, "to_dict")
            else vars(business_profiles_one)
        )
        if business_profiles_one
        else business_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"business_profiles_one": business_profiles_one},
    }
    return res


async def post_business_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostBusinessProfiles,
):
    job_id: Union[int, float] = raw_data.job_id
    business_name: str = raw_data.business_name
    pillars: str = raw_data.pillars
    target_audience: str = raw_data.target_audience

    record_to_be_added = {
        "job_id": job_id,
        "pillars": pillars,
        "business_name": business_name,
        "target_audience": target_audience,
    }
    new_business_profiles = models.BusinessProfiles(**record_to_be_added)
    db.add(new_business_profiles)
    db.commit()
    db.refresh(new_business_profiles)
    business_profiles_inserted_record = new_business_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "business_profiles_inserted_record": business_profiles_inserted_record
        },
    }
    return res


async def put_business_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBusinessProfilesId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    business_name: str = raw_data.business_name
    pillars: str = raw_data.pillars
    target_audience: str = raw_data.target_audience

    query = db.query(models.BusinessProfiles)
    query = query.filter(and_(models.BusinessProfiles.id == id))
    business_profiles_edited_record = query.first()

    if business_profiles_edited_record:
        for key, value in {
            "id": id,
            "job_id": job_id,
            "pillars": pillars,
            "business_name": business_name,
            "target_audience": target_audience,
        }.items():
            setattr(business_profiles_edited_record, key, value)

        db.commit()

        db.refresh(business_profiles_edited_record)

        business_profiles_edited_record = (
            business_profiles_edited_record.to_dict()
            if hasattr(business_profiles_edited_record, "to_dict")
            else vars(business_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"business_profiles_edited_record": business_profiles_edited_record},
    }
    return res


async def delete_business_profiles_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.BusinessProfiles)
    query = query.filter(and_(models.BusinessProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        business_profiles_deleted = record_to_delete.to_dict()
    else:
        business_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"business_profiles_deleted": business_profiles_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """b-wa3rgtQyc2UypauWfV3etLwtJuWl78c5rWspt9v04="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """b-wa3rgtQyc2UypauWfV3etLwtJuWl78c5rWspt9v04="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """b-wa3rgtQyc2UypauWfV3etLwtJuWl78c5rWspt9v04=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": user_profile},
    }
    return res
