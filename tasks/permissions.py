from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj) -> bool:
        """
        Return True if the request is safe (GET, HEAD, OPTIONS)
        or the requesting user created the object.
        """
        if request.method in SAFE_METHODS:
            return True
        # Tasks have `created_by`, comments have `author`
        owner = getattr(obj, "created_by", None) or getattr(obj, "author", None)
        return owner == request.user


class IsCommentAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj) -> bool:
        """
        Return True for safe methods or when the user is the comment author.
        """
        if request.method in SAFE_METHODS:
            return True
        return obj.author == request.user
