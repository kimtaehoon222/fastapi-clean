from abc import ABCMeta, abstractmethod
from user.domain.user import User

class IUserRepository(metaclass=ABCMeta):
    @abstractmethod
    def save(self, user: User):
        raise NotImplementedError()

    @abstractmethod
    def find_by_email(self,mail: str) -> User:
        """
        이메일로 유저를 검색,
        검색한 유저가 있으면 422 에러
        """
        raise NotImplementedError()
